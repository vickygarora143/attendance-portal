# -*- coding: utf-8 -*-
"""Policy compliance module — read a policy, take the assessment, get certified.

Agents are routed here on login while any policy is still due (gate is
controlled by POLICY_GATE in app.py). Admins can preview and take test attempts
without affecting compliance records.
"""
import json
import random
from datetime import date, datetime, timedelta

from flask import (Blueprint, render_template, request, redirect, url_for,
                   flash, session, abort)

from models import (db, Policy, PolicyQuestion, PolicyAttempt, PolicyAnswer,
                    Employee)
from helpers import login_required, role_required, current_user, audit

bp = Blueprint("policy", __name__)

TEST_NOTE = "TEST ATTEMPT — not counted towards compliance."


# ------------------------------------------------------------------ helpers
def cycle_for(policy, d=None):
    """Which compliance period are we in for this policy?"""
    d = d or date.today()
    f = (policy.frequency or "annual").lower()
    if f == "once":
        return "once"
    if f == "semiannual":
        return "%d-H%d" % (d.year, 1 if d.month <= 6 else 2)
    if f == "quarterly":
        return "%d-Q%d" % (d.year, (d.month - 1) // 3 + 1)
    if f == "monthly":
        return d.strftime("%Y-%m")
    return str(d.year)


def attempts_used(policy, employee_id, cycle):
    return PolicyAttempt.query.filter_by(policy_id=policy.id, employee_id=employee_id,
                                         cycle=cycle) \
        .filter(PolicyAttempt.submitted_at.isnot(None), PolicyAttempt.test_mode.isnot(True)) \
        .count()


def passed_attempt(policy, employee_id, cycle):
    return PolicyAttempt.query.filter_by(policy_id=policy.id, employee_id=employee_id,
                                         cycle=cycle, passed=True, version=policy.version) \
        .filter(PolicyAttempt.test_mode.isnot(True)) \
        .order_by(PolicyAttempt.submitted_at.desc()).first()


def status_for(policy, emp):
    """Compliance status for one employee."""
    if emp is None:
        return {"done": False, "passed": False, "attempts": 0, "left": 0,
                "best": None, "cycle": cycle_for(policy), "blocked": False}
    cyc = cycle_for(policy)
    p = passed_attempt(policy, emp.id, cyc)
    used = attempts_used(policy, emp.id, cyc)
    maxa = policy.max_attempts or 2
    return {
        "done": bool(p),
        "passed": bool(p),
        "attempts": used,
        "left": max(0, maxa - used),
        "best": p,
        "cycle": cyc,
        "blocked": (not p) and used >= maxa,
    }


def pending_for(u):
    """Active policies still due for this user (used by the login gate).

    Two queries in total so the free-tier database stays fast.
    """
    emp = getattr(u, "employee", None)
    if not emp or u.role != "agent":
        return []
    policies = Policy.query.filter_by(office_id=emp.office_id, active=True) \
        .order_by(Policy.id).all()
    if not policies:
        return []
    atts = PolicyAttempt.query.filter(
        PolicyAttempt.policy_id.in_([p.id for p in policies]),
        PolicyAttempt.employee_id == emp.id,
        PolicyAttempt.submitted_at.isnot(None)).all()

    out = []
    for p in policies:
        cyc = cycle_for(p)
        lst = [a for a in atts
               if a.policy_id == p.id and a.cycle == cyc and not a.test_mode]
        if any(a.passed and a.version == p.version for a in lst):
            continue
        if len(lst) >= (p.max_attempts or 2):
            continue                       # exhausted -> flagged for HR, not a lockout
        out.append(p)
    return out


def _office_policies(office_id):
    return Policy.query.filter_by(office_id=office_id, active=True).order_by(Policy.id).all()


def _decode(policy):
    return (json.loads(policy.body or "[]"),
            json.loads(policy.dos or "[]"),
            json.loads(policy.donts or "[]"))


def _code_policy(code):
    u = current_user()
    emp = getattr(u, "employee", None)
    office_id = emp.office_id if emp else u.office_id
    p = Policy.query.filter_by(office_id=office_id, code=code).first()
    if not p:
        abort(404)
    return p


def _pct(part, whole):
    return int(round(part * 100.0 / whole)) if whole else 0


def _bulk_status(policy, emps, atts):
    """Same as status_for but for many employees using one query result."""
    cyc = cycle_for(policy)
    maxa = policy.max_attempts or 2
    by = {}
    for a in atts:
        if a.employee_id is None or a.cycle != cyc:
            continue
        if not a.submitted_at or a.test_mode:
            continue
        by.setdefault(a.employee_id, []).append(a)

    out = {}
    for e in emps:
        lst = by.get(e.id, [])
        passed = [a for a in lst if a.passed and a.version == policy.version]
        best = max(passed, key=lambda a: a.submitted_at) if passed else None
        used = len(lst)
        out[e.id] = {"done": bool(best), "passed": bool(best), "attempts": used,
                     "left": max(0, maxa - used), "best": best, "cycle": cyc,
                     "blocked": (not best) and used >= maxa}
    return out


# ------------------------------------------------------------------ agent side
@bp.route("/policies")
@login_required
def index():
    u = current_user()
    emp = getattr(u, "employee", None)
    office_id = emp.office_id if emp else u.office_id
    if not office_id:
        flash("No office assigned to your account.", "danger")
        return redirect(url_for("auth.home"))

    rows = []
    for p in _office_policies(office_id):
        st = status_for(p, emp) if emp else {
            "done": False, "passed": False, "attempts": 0, "left": 0,
            "best": None, "cycle": cycle_for(p), "blocked": False}
        rows.append({"p": p, "st": st})

    done = sum(1 for r in rows if r["st"]["done"])
    return render_template("policies.html", rows=rows, done=done, total=len(rows),
                           is_admin=u.role in ("admin", "super_admin"), emp=emp)


@bp.route("/policies/<code>")
@login_required
def view(code):
    u = current_user()
    emp = getattr(u, "employee", None)
    p = _code_policy(code)
    body, dos, donts = _decode(p)
    st = status_for(p, emp) if emp else {
        "done": False, "passed": False, "attempts": 0, "left": 0, "best": None,
        "cycle": cycle_for(p), "blocked": False}
    return render_template("policy_view.html", p=p, body=body, dos=dos, donts=donts,
                           st=st, is_admin=u.role in ("admin", "super_admin"), emp=emp)


@bp.route("/policies/<code>/exam", methods=["GET", "POST"])
@login_required
def exam(code):
    u = current_user()
    emp = getattr(u, "employee", None)
    p = _code_policy(code)
    is_admin = u.role in ("admin", "super_admin")
    if not emp and not is_admin:
        flash("Your login is not linked to an employee record.", "danger")
        return redirect(url_for("auth.home"))

    cyc = cycle_for(p)
    if emp and not is_admin:
        st = status_for(p, emp)
        if st["done"]:
            flash("You have already passed this assessment.", "info")
            return redirect(url_for(".view", code=code))
        if st["blocked"]:
            flash("The maximum number of attempts is reached. Please contact HR.", "danger")
            return redirect(url_for(".view", code=code))

    if request.method == "POST":
        return _submit(p, emp, is_admin)

    qs = [q for q in p.questions if q.active]
    if not qs:
        flash("This assessment has no questions yet.", "danger")
        return redirect(url_for(".view", code=code))
    n = min(p.n_questions or len(qs), len(qs))
    chosen = random.sample(qs, n)

    # drop abandoned attempts (opened but never submitted) older than 2 hours
    cutoff = datetime.utcnow() - timedelta(hours=2)
    stale = PolicyAttempt.query.filter(
        PolicyAttempt.policy_id == p.id,
        PolicyAttempt.employee_id == (emp.id if emp else None),
        PolicyAttempt.user_id == u.id,
        PolicyAttempt.submitted_at.is_(None),
        PolicyAttempt.started_at < cutoff).all()
    if stale:
        PolicyAnswer.query.filter(
            PolicyAnswer.attempt_id.in_([a.id for a in stale])) \
            .delete(synchronize_session=False)
        for a in stale:
            db.session.delete(a)
        db.session.commit()

    served = []
    for q in chosen:
        opts = json.loads(q.options or "[]")
        order = list(range(len(opts)))
        random.shuffle(order)          # keep the original index as the value
        served.append({"q": q, "order": order,
                       "opts": [(i, opts[i]) for i in order]})

    att = PolicyAttempt(policy_id=p.id, employee_id=emp.id if emp else None,
                        user_id=u.id, version=p.version, cycle=cyc,
                        total=len(served), test_mode=is_admin and emp is None,
                        ip=request.headers.get("X-Forwarded-For", request.remote_addr or "")[:64],
                        user_agent=(request.headers.get("User-Agent") or "")[:220])
    db.session.add(att)
    db.session.commit()

    return render_template("policy_exam.html", p=p, served=served, att=att,
                           is_test=(is_admin and emp is None),
                           orders=_orders_str(served), picked=None, signature="",
                           error=None,
                           expect_name=(emp.name if (emp and not is_admin) else None))


def _norm_name(s):
    return " ".join((s or "").split()).lower()


def _orders_str(served):
    """Remember the option order so a validation retry shows the same page."""
    return ";".join("%d:%s" % (s["q"].id, ",".join(str(i) for i in s["order"]))
                    for s in served)


def _orders_dict(raw):
    out = {}
    for part in (raw or "").split(";"):
        if ":" not in part:
            continue
        k, v = part.split(":", 1)
        try:
            out[k.strip()] = [int(x) for x in v.split(",") if x.strip() != ""]
        except ValueError:
            pass
    return out


def _served_from_qids(p, qids, orders):
    served = []
    for qid in qids:
        q = db.session.get(PolicyQuestion, qid)
        if not q or q.policy_id != p.id or not q.active:
            continue
        opts = json.loads(q.options or "[]")
        n = len(opts)
        order = list(range(n))
        cand = orders.get(str(qid))
        if cand and len(cand) == n and sorted(cand) == list(range(n)):
            order = cand
        served.append({"q": q, "order": order,
                       "opts": [(i, opts[i]) for i in order]})
    return served


def _submit(p, emp, is_admin):
    u = current_user()
    try:
        aid = int(request.form.get("attempt_id") or 0)
    except ValueError:
        aid = 0
    att = db.session.get(PolicyAttempt, aid)
    if not att or att.policy_id != p.id or att.user_id != u.id or att.submitted_at:
        flash("This attempt is no longer valid. Please start again.", "warning")
        return redirect(url_for(".view", code=p.code))

    qids = []
    for v in request.form.getlist("qids"):
        try:
            qids.append(int(v))
        except ValueError:
            pass

    served = _served_from_qids(p, qids, _orders_dict(request.form.get("orders")))
    if not served:
        flash("This attempt is no longer valid. Please start again.", "warning")
        return redirect(url_for(".view", code=p.code))

    picked = {s["q"].id: (request.form.get("q_%d" % s["q"].id) or "") for s in served}
    signature = (request.form.get("signature_name") or "").strip()
    expect = emp.name if (emp and not is_admin) else None

    def again(message):
        """Show the same paper again with the answers kept."""
        audit("policy.signature_rejected",
              "policy=%s user=%s typed=%r" % (p.code, u.username, signature[:40]))
        db.session.commit()
        return render_template("policy_exam.html", p=p, served=served, att=att,
                               is_test=(is_admin and emp is None),
                               orders=_orders_str(served), picked=picked,
                               signature=signature, error=message,
                               expect_name=expect), 200

    blank = [s for s in served if not picked.get(s["q"].id)]
    if blank:
        return again("Answer every question before submitting. "
                     "%d question%s still blank." % (len(blank), "" if len(blank) == 1 else "s"))
    if not signature:
        return again("Type your full name in the declaration box to sign.")
    if expect and _norm_name(signature) != _norm_name(expect):
        return again("The name you typed does not match the employee record. "
                     "Type your full name exactly as shown: %s." % expect)

    # score
    answers = []
    score = 0
    for s in served:
        q = s["q"]
        raw = picked.get(q.id)
        chosen = [int(raw)] if raw not in (None, "") else []
        correct = json.loads(q.correct or "[]")
        ok = sorted(chosen) == sorted(correct)
        score += 1 if ok else 0
        answers.append(PolicyAnswer(attempt_id=att.id, question_id=q.id,
                                    chosen=json.dumps(chosen), is_correct=ok))

    total = len(served)
    pct = _pct(score, total)
    timed_out = False
    if att.started_at:
        mins = (datetime.utcnow() - att.started_at).total_seconds() / 60.0
        timed_out = mins > (p.time_limit or 15) + 1

    att.score = score
    att.total = total
    att.passed = pct >= (p.pass_mark or 80)
    att.timed_out = timed_out
    att.signature_name = signature
    att.submitted_at = datetime.utcnow()
    db.session.add_all(answers)
    db.session.commit()

    audit("policy.attempt",
          "policy=%s v%s score=%d/%d passed=%s test=%s user=%s"
          % (p.code, p.version, score, total, att.passed, att.test_mode, u.username))
    db.session.commit()
    return redirect(url_for(".result", code=p.code, aid=att.id))


@bp.route("/policies/<code>/result/<int:aid>")
@login_required
def result(code, aid):
    u = current_user()
    emp = getattr(u, "employee", None)
    p = _code_policy(code)
    att = db.session.get(PolicyAttempt, aid)
    if not att or att.policy_id != p.id or att.user_id != u.id:
        abort(404)
    st = status_for(p, emp) if emp else {
        "attempts": 0, "left": 0, "blocked": False, "done": att.passed}
    rows = []
    for a, q in db.session.query(PolicyAnswer, PolicyQuestion) \
            .join(PolicyQuestion, PolicyQuestion.id == PolicyAnswer.question_id) \
            .filter(PolicyAnswer.attempt_id == att.id) \
            .order_by(PolicyQuestion.seq).all():
        try:
            opts = json.loads(q.options or "[]")
        except Exception:
            opts = []
        try:
            chosen = json.loads(a.chosen or "[]")
        except Exception:
            chosen = []
        try:
            correct = json.loads(q.correct or "[]")
        except Exception:
            correct = []
        rows.append({
            "q": q, "ok": a.is_correct,
            "chosen": [opts[i] for i in chosen if 0 <= i < len(opts)],
            "correct": [opts[i] for i in correct if 0 <= i < len(opts)],
        })

    next_p = None
    if emp and not att.test_mode:
        due = pending_for(u)
        if due:
            next_p = due[0]

    return render_template("policy_result.html", p=p, att=att, st=st, rows=rows,
                           next_p=next_p,
                           is_test=bool(att.test_mode or (not emp)))


@bp.route("/policies/<code>/certificate/<int:aid>")
@login_required
def certificate(code, aid):
    u = current_user()
    p = _code_policy(code)
    att = db.session.get(PolicyAttempt, aid)
    if not att or att.policy_id != p.id or att.user_id != u.id:
        abort(404)
    if not att.passed:
        flash("A certificate is available only after a passed assessment.", "warning")
        return redirect(url_for(".result", code=code, aid=aid))
    name = (att.employee.name if att.employee else (att.signature_name or u.username))
    return render_template("policy_certificate.html", p=p, att=att, name=name,
                           company="Goodwill Debt Services",
                           specimen=bool(att.test_mode))


# ------------------------------------------------------------------ admin side
@bp.route("/admin/policies")
@login_required
@role_required("admin", "super_admin")
def admin_policies():
    u = current_user()
    office_id = u.office_id or (u.employee.office_id if u.employee else None)
    if not office_id:
        flash("No office assigned to your account.", "danger")
        return redirect(url_for("super.home"))

    emps = Employee.query.filter_by(office_id=office_id).order_by(Employee.name).all()
    rows = []
    for p in Policy.query.filter_by(office_id=office_id).order_by(Policy.id).all():
        atts = PolicyAttempt.query.filter_by(policy_id=p.id).all()
        st = _bulk_status(p, emps, atts)
        done = sum(1 for e in emps if st[e.id]["done"])
        rows.append({"p": p, "done": done, "total": len(emps),
                     "pct": _pct(done, len(emps))})
    return render_template("admin_policies.html", rows=rows, emps=len(emps))


@bp.route("/admin/policies/<int:pid>/compliance")
@login_required
@role_required("admin", "super_admin")
def admin_compliance(pid):
    p = db.session.get(Policy, pid) or abort(404)
    emps = Employee.query.filter_by(office_id=p.office_id).order_by(Employee.name).all()
    atts = PolicyAttempt.query.filter_by(policy_id=p.id).all()
    st = _bulk_status(p, emps, atts)
    rows = [{"e": e, "st": st[e.id]} for e in emps]
    pending = [r for r in rows if not r["st"]["done"]]
    return render_template("admin_policy_compliance.html", p=p, rows=rows,
                           pending=len(pending))


@bp.route("/admin/policies/<int:pid>/toggle", methods=["POST"])
@login_required
@role_required("admin", "super_admin")
def admin_toggle(pid):
    p = db.session.get(Policy, pid) or abort(404)
    p.active = not p.active
    db.session.commit()
    audit("policy.toggle", "policy=%s active=%s" % (p.code, p.active))
    db.session.commit()
    flash("%s is now %s." % (p.title, "active" if p.active else "inactive"), "success")
    return redirect(url_for(".admin_policies"))


@bp.route("/admin/policies/<int:pid>/reset/<int:eid>", methods=["POST"])
@login_required
@role_required("admin", "super_admin")
def admin_reset(pid, eid):
    """Give one employee a fresh set of attempts for the current cycle."""
    p = db.session.get(Policy, pid) or abort(404)
    emp = db.session.get(Employee, eid)
    if not emp or emp.office_id != p.office_id:
        abort(404)
    cyc = cycle_for(p)
    ids = [a.id for a in PolicyAttempt.query.filter_by(
        policy_id=p.id, employee_id=emp.id, cycle=cyc).all()]
    if ids:
        PolicyAnswer.query.filter(PolicyAnswer.attempt_id.in_(ids)) \
            .delete(synchronize_session=False)
    n = PolicyAttempt.query.filter_by(policy_id=p.id, employee_id=emp.id, cycle=cyc) \
        .delete(synchronize_session=False)
    db.session.commit()
    audit("policy.reset", "policy=%s employee=%s attempts_cleared=%d"
          % (p.code, emp.emp_id, n))
    db.session.commit()
    flash("Attempts reset for %s. They can take the assessment again." % emp.name, "success")
    return redirect(url_for(".admin_compliance", pid=p.id))
