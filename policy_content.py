# -*- coding: utf-8 -*-
"""Policy content and assessment question bank for Goodwill Debt Services.

Written in simple, everyday English so every team member can understand it.
Each policy has a short body, a Do / Do Not list, and exactly 5 questions
that cover only the most important points.
"""

COMPANY = "Goodwill Debt Services"

POLICIES = [
    # ------------------------------------------------------------------ POSH
    {
        "code": "posh",
        "title": "POSH & Workplace Respect",
        "category": "Workplace conduct",
        "version": "2.0",
        "frequency": "annual",
        "pass_mark": 80,
        "n_questions": 5,
        "summary": "No sexual harassment at work. How to complain, who handles it, "
                   "and the protection you get.",
        "body": [
            {"h": "Purpose",
             "p": "Goodwill Debt Services does not allow sexual harassment. "
                  "This rule is for every employee, trainee, vendor and visitor, "
                  "inside the office and during company work."},
            {"h": "What counts as harassment",
             "p": "Any behaviour you do not want, such as: touching without permission, "
                  "asking for sexual favours, dirty jokes or comments, showing vulgar "
                  "pictures, unwanted messages, calls or gifts, or anything that makes "
                  "the workplace feel unsafe or insulting."},
            {"h": "Who handles complaints",
             "p": "An internal committee handles every complaint. Presiding Officer: "
                  "Jignasha (HR). Member: Centre Head. You can go to either of them "
                  "directly. You do not need your Team Leader's permission."},
            {"h": "How to report",
             "p": "Give your complaint in writing (email or letter) to the Presiding "
                  "Officer as early as possible. Write what happened, when, where and "
                  "who saw it. If you cannot write, HR will write it for you."},
            {"h": "What happens next",
             "p": "The committee will check the complaint fairly and privately. Both "
                  "sides get a chance to speak. You will be told the next steps in "
                  "writing."},
            {"h": "Protection from revenge",
             "p": "Nobody can punish, threaten or trouble you for making a complaint "
                  "or for being a witness. Doing so is also a serious violation."},
            {"h": "Consequences",
             "p": "If the complaint is proved, the person can face strict action, up to "
                  "loss of job, and legal action if needed."},
        ],
        "dos": [
            "Treat every colleague with respect.",
            "Report unwanted behaviour to Jignasha (HR) or the Centre Head.",
            "Keep the complaint and the case private.",
            "Help a colleague who makes a complaint.",
            "Tell the truth if you are a witness.",
        ],
        "donts": [
            "No unwanted comments, jokes, messages or touching.",
            "Do not ask for or offer favours for work benefits.",
            "Do not trouble or punish a person who complains.",
            "Do not discuss a running case with other colleagues.",
            "Do not make a complaint that you know is false.",
        ],
        "questions": [
            {"text": "A colleague keeps sending you messages you do not want. What should you do?",
             "options": ["Reply so that it stops",
                         "Tell Jignasha (HR) or the Centre Head",
                         "Send the messages to the team group",
                         "Say nothing and keep working"],
             "correct": [1],
             "explanation": "Unwanted messages are harassment. Tell the committee."},
            {"text": "Who is the Presiding Officer of the internal committee?",
             "options": ["The Centre Head", "Jignasha from HR", "Any senior agent",
                         "The client"],
             "correct": [1],
             "explanation": "Jignasha from HR is the Presiding Officer."},
            {"text": "A person complains about harassment. Can the team trouble or punish "
                     "that person for complaining?",
             "options": ["Yes, if the complaint is false", "Yes, but only a manager",
                         "No, never", "Only after the case ends"],
             "correct": [2],
             "explanation": "Revenge against a person who complains is a serious violation."},
            {"text": "How should you make a harassment complaint?",
             "options": ["Tell a friend in the canteen",
                         "Write to the Presiding Officer or the Centre Head",
                         "Post it on social media", "Tell the customer"],
             "correct": [1],
             "explanation": "A written complaint gives a clear record."},
            {"text": "If a harassment case is proved, what can happen?",
             "options": ["Only a small warning", "No action at all",
                         "Strict action, up to loss of job and legal action",
                         "A salary increase"],
             "correct": [2],
             "explanation": "Harassment can lead to loss of job and legal action."},
        ],
    },
    # ------------------------------------------------------------------ DATA
    {
        "code": "data",
        "title": "Data Leakage & Confidentiality",
        "category": "Client data",
        "version": "2.0",
        "frequency": "semiannual",
        "pass_mark": 80,
        "n_questions": 5,
        "summary": "Customer data must stay private. Where you can use it, what is "
                   "not allowed, and what to do if data is lost.",
        "body": [
            {"h": "Purpose",
             "p": "This rule is about customer data given to you for collection work. "
                  "It must stay fully private. No leakage, by mistake or on purpose."},
            {"h": "What is confidential",
             "p": "Customer name, phone numbers, due amount, loan amount, address and "
                  "any other personal or money information about the customer."},
            {"h": "Allowed use",
             "p": "Use the data only for the collection work given to you. Nothing else."},
            {"h": "Your duties",
             "p": "Keep the data safe, on paper and on computer. Report any doubt or leak "
                  "at once to your supervisor or management. When your work ends, give "
                  "back or destroy all data."},
            {"h": "Not allowed",
             "p": "Do not keep data on your personal phone or laptop. Do not send it on "
                  "WhatsApp, personal email or any other app. Do not take screenshots, "
                  "photos or printouts. Do not talk about a customer with anyone who is "
                  "not working on that case."},
            {"h": "Consequences",
             "p": "Any leak is a serious violation. It can lead to loss of job, legal "
                  "action under data laws, a money penalty, and reporting to banks or "
                  "authorities if needed."},
        ],
        "dos": [
            "Use customer data only for your own collection work.",
            "Lock your screen and keep papers safe.",
            "Report a leak or a doubt at once to your supervisor.",
            "Give back or destroy all data when your work ends.",
            "Check who you are talking to before sharing account details.",
        ],
        "donts": [
            "Do not keep customer data on your personal phone or laptop.",
            "Do not send data on WhatsApp, personal email or any other app.",
            "Do not take screenshots, photos or printouts of customer data.",
            "Do not talk about a customer with outsiders.",
            "Do not take customer data out of the office without approval.",
        ],
        "questions": [
            {"text": "You can use customer data:",
             "options": ["For anything you like", "Only for your assigned collection work",
                         "For your own business", "To share with friends"],
             "correct": [1],
             "explanation": "Data is given only for the work assigned to you."},
            {"text": "Can you keep customer data on your personal phone?",
             "options": ["Yes", "Yes, if it has a password", "No, never",
                         "Yes, for one day"],
             "correct": [2],
             "explanation": "Personal phones and laptops are never allowed."},
            {"text": "You think customer data has leaked. What should you do?",
             "options": ["Wait and see", "Tell your supervisor or management at once",
                         "Hide it", "Delete everything"],
             "correct": [1],
             "explanation": "Quick reporting reduces the damage."},
            {"text": "Can you send customer data on WhatsApp or personal email?",
             "options": ["Yes, with Team Leader permission", "Yes, after office hours",
                         "No, never", "Yes, if the file is small"],
             "correct": [2],
             "explanation": "Only approved office systems may be used."},
            {"text": "When your work with a customer ends, the data must be:",
             "options": ["Kept for later use", "Given back or destroyed",
                         "Copied to your drive", "Given to another agent"],
             "correct": [1],
             "explanation": "Give back or destroy all data when your work ends."},
        ],
    },
    # ------------------------------------------------------------------ CONDUCT
    {
        "code": "conduct",
        "title": "Code of Conduct & Team Unity",
        "category": "Workplace conduct",
        "version": "2.0",
        "frequency": "annual",
        "pass_mark": 80,
        "n_questions": 5,
        "summary": "How we behave with each other: respect, no bullying, no "
                   "discrimination, and how to raise a problem.",
        "body": [
            {"h": "Purpose",
             "p": "A team that respects each other works better. This code tells you "
                  "the basic behaviour expected from every employee."},
            {"h": "Respect",
             "p": "Talk to colleagues, customers and visitors politely. If you disagree, "
                  "solve it calmly and in private. Never shout, abuse or insult anyone "
                  "in front of others."},
            {"h": "Team unity",
             "p": "Help your team, share work knowledge and help new people settle in. "
                  "Competition is fine only when you respect your colleagues."},
            {"h": "No bullying",
             "p": "Bullying means repeated insults, threats, keeping someone out, "
                  "insulting remarks or ganging up. It is a serious violation, whether "
                  "it comes from a colleague or a senior."},
            {"h": "Equal treatment",
             "p": "Bad behaviour or remarks about caste, religion, gender, region, "
                  "language or disability are not allowed."},
            {"h": "Raising a problem",
             "p": "If you cannot solve a problem with your Team Leader, tell HR. Every "
                  "such case is handled privately."},
        ],
        "dos": [
            "Speak politely, even when you are under pressure.",
            "Help new joiners and share work knowledge.",
            "Solve disagreements in private and calmly.",
            "Report bullying or discrimination to your Team Leader or HR.",
            "Keep customer and colleague information private.",
        ],
        "donts": [
            "No abusive, insulting or threatening words.",
            "No bullying, keeping someone out, or ganging up.",
            "No remarks about caste, religion, gender or region.",
            "No rumours or personal attacks on social media.",
            "No unfair treatment of any colleague.",
        ],
        "questions": [
            {"text": "What does team unity mean?",
             "options": ["Hiding a colleague's mistake", "Respecting and helping each other",
                         "Not talking to anyone", "Winning by any way"],
             "correct": [1],
             "explanation": "Unity is built on respect and help."},
            {"text": "Bullying a colleague is:",
             "options": ["Normal in a sales team", "A serious violation",
                         "Allowed if their work is low", "A Team Leader's right"],
             "correct": [1],
             "explanation": "Bullying is a serious violation."},
            {"text": "You have a fight with a colleague. What is the right way?",
             "options": ["Shout in front of the team",
                         "Talk calmly in private, or tell your Team Leader or HR",
                         "Spread rumours", "Stop working"],
             "correct": [1],
             "explanation": "Solve it calmly or through your Team Leader or HR."},
            {"text": "Is it allowed to make bad remarks about someone's caste, religion "
                     "or gender?",
             "options": ["Yes, always", "No, never", "Yes, as a joke",
                         "Only outside the office"],
             "correct": [1],
             "explanation": "Equal treatment is a must. Such remarks are never allowed."},
            {"text": "What can happen if you break the conduct rules again and again?",
             "options": ["Nothing", "Disciplinary action", "A reward", "An extra break"],
             "correct": [1],
             "explanation": "Repeated breaking of rules leads to disciplinary action."},
        ],
    },
    # ------------------------------------------------------------------ ETHICS
    {
        "code": "ethics",
        "title": "Collection Ethics & Customer Handling",
        "category": "Client data",
        "version": "2.0",
        "frequency": "semiannual",
        "pass_mark": 80,
        "n_questions": 5,
        "summary": "Fair collection: calling hours, telling your name, no threats, "
                   "keeping the loan private, and handling angry customers.",
        "body": [
            {"h": "Purpose",
             "p": "Collection work follows rules. Every call represents the client and "
                  "the company. Fair practice protects the customer, the client and you."},
            {"h": "Calling hours",
             "p": "Call customers only between 8:00 am and 7:00 pm, unless the customer "
                  "has agreed to another time. Never call at night."},
            {"h": "Tell your name",
             "p": "At the start of every call, say your name, the company name and the "
                  "reason for the call."},
            {"h": "Never do this",
             "p": "No threats, bad words, fear, false legal warnings, public shaming, or "
                  "telling neighbours, relatives or employers about the loan."},
            {"h": "Angry customers",
             "p": "If a customer is shouting, stay calm. Do not shout back. End the call "
                  "politely and tell your supervisor."},
            {"h": "Records",
             "p": "Write down every call and its result. Never delete or change call "
                  "records."},
        ],
        "dos": [
            "Call only between 8:00 am and 7:00 pm.",
            "Tell your name and the company name at the start.",
            "Stay calm and polite, even if the customer is rude.",
            "Respect a 'do not call' request and record it.",
            "Write down every call and report customer complaints.",
        ],
        "donts": [
            "Do not threaten, abuse or frighten a customer.",
            "Do not make false legal threats or false promises.",
            "Do not talk about the loan with neighbours, relatives or employers.",
            "Do not call outside the allowed hours.",
            "Do not delete or change call records.",
        ],
        "questions": [
            {"text": "What are the allowed calling hours?",
             "options": ["6:00 am to 9:00 pm", "8:00 am to 7:00 pm", "Any time",
                         "Only at night"],
             "correct": [1],
             "explanation": "Calls are allowed only between 8:00 am and 7:00 pm."},
            {"text": "At the start of a collection call, you must:",
             "options": ["Tell your name and the company name", "Hide your name",
                         "Speak very loudly", "Call from a personal number"],
             "correct": [0],
             "explanation": "Always tell your name and the company name."},
            {"text": "Can you threaten a customer or use bad words?",
             "options": ["Yes, if the amount is big", "No, never",
                         "Yes, after 7:00 pm", "Yes, if the customer is rude"],
             "correct": [1],
             "explanation": "Threats and bad words are never allowed."},
            {"text": "Who can you talk about the customer's loan with?",
             "options": ["Their neighbours", "Their relatives",
                         "Only the customer and approved people", "Other customers"],
             "correct": [2],
             "explanation": "Never tell a third person about a customer's loan."},
            {"text": "A customer is shouting at you. What should you do?",
             "options": ["Shout back",
                         "Stay calm, end the call politely and tell your supervisor",
                         "Threaten them", "Call their family"],
             "correct": [1],
             "explanation": "Stay calm, end the call and report it."},
        ],
    },
    # ------------------------------------------------------------------ DRESS
    {
        "code": "dress",
        "title": "Dress Code & Grooming",
        "category": "Workplace conduct",
        "version": "2.0",
        "frequency": "annual",
        "pass_mark": 80,
        "n_questions": 5,
        "summary": "What to wear at work: clean, professional clothes that respect "
                   "the office and the customers.",
        "body": [
            {"h": "Purpose",
             "p": "We meet customers and represent the company. Clean, professional "
                  "clothes build trust."},
            {"h": "For women",
             "p": "Kurti or kurta, saree, shirt with trousers, or a salwar suit. Tops "
                  "must not show the stomach. Do not wear shorts, very low necks or very "
                  "short skirts."},
            {"h": "For men",
             "p": "Shirt with trousers, a polo, or neat jeans. Torn or cut jeans, shorts, "
                  "sleeveless shirts and flip-flops are not allowed."},
            {"h": "General",
             "p": "Clothes should be clean and ironed. Look neat and tidy. Do not wear "
                  "anything revealing or offensive."},
        ],
        "dos": [
            "Wear clean, ironed, professional clothes.",
            "Keep your hair and grooming neat.",
            "Wear closed shoes or proper sandals.",
            "Ask HR or your Team Leader if you are not sure.",
        ],
        "donts": [
            "No crop tops or tops that show the stomach.",
            "No torn or cut jeans for men.",
            "No shorts, sleeveless shirts or flip-flops.",
            "No revealing, offensive or unprofessional clothes.",
        ],
        "questions": [
            {"text": "Which dress is fine for women at work?",
             "options": ["Crop top and shorts", "Kurti, saree, or shirt with trousers",
                         "Beach dress", "Night suit"],
             "correct": [1],
             "explanation": "Kurti, saree or shirt with trousers are fine."},
            {"text": "Which is NOT allowed for women?",
             "options": ["Kurti", "Saree", "A top that shows the stomach", "Salwar suit"],
             "correct": [2],
             "explanation": "Tops must not show the stomach."},
            {"text": "Are torn (cut) jeans allowed for men?",
             "options": ["Yes", "No", "Only on Monday", "Only with a jacket"],
             "correct": [1],
             "explanation": "Torn or cut jeans are not allowed."},
            {"text": "What footwear is allowed at work?",
             "options": ["Flip-flops", "Closed shoes or proper sandals", "Bare feet",
                         "Sports spikes"],
             "correct": [1],
             "explanation": "Wear closed shoes or proper sandals."},
            {"text": "Why does the dress code matter?",
             "options": ["It is a fashion show",
                         "We meet customers and represent the company",
                         "It increases salary", "It is optional"],
             "correct": [1],
             "explanation": "We represent the company in front of customers."},
        ],
    },
    # ------------------------------------------------------------------ NOTICE
    {
        "code": "notice",
        "title": "Resignation, Notice Period & Exit",
        "category": "Employment terms",
        "version": "2.0",
        "frequency": "annual",
        "pass_mark": 80,
        "n_questions": 5,
        "summary": "How to resign the right way: 30 days notice to HR, handover, "
                   "exit clearance and final settlement.",
        "body": [
            {"h": "Notice period",
             "p": "The notice period is 30 days. It starts from the date HR accepts your "
                  "written resignation."},
            {"h": "How to resign",
             "p": "Give your resignation in writing to HR. Telling a colleague or Team "
                  "Leader by mouth is not a valid resignation."},
            {"h": "During notice",
             "p": "Keep doing your work, finish a proper handover and help with the exit "
                  "process."},
            {"h": "Exit clearance",
             "p": "Give back company property, give back or destroy all customer data, "
                  "and take clearance from your Team Leader and HR."},
            {"h": "Final settlement",
             "p": "Your final money is processed after exit clearance and handover are "
                  "complete, as per company policy."},
            {"h": "Leaving without notice",
             "p": "Leaving without notice is a policy violation. Money may be recovered "
                  "as per your appointment terms."},
        ],
        "dos": [
            "Give your resignation in writing to HR.",
            "Serve the full 30-day notice period.",
            "Finish a proper handover.",
            "Give back company property and all customer data.",
            "Take exit clearance from your Team Leader and HR.",
        ],
        "donts": [
            "Do not resign only by mouth to a colleague.",
            "Do not stop coming to work without telling HR.",
            "Do not take customer data with you.",
            "Do not leave without finishing handover.",
            "Do not share company information after you leave.",
        ],
        "questions": [
            {"text": "How long is the notice period?",
             "options": ["7 days", "15 days", "30 days", "60 days"],
             "correct": [2],
             "explanation": "The notice period is 30 days."},
            {"text": "How should you give your resignation?",
             "options": ["Tell a colleague", "In writing to HR",
                         "Post it on social media", "Just stop coming"],
             "correct": [1],
             "explanation": "Resignation must be in writing to HR."},
            {"text": "During the notice period you should:",
             "options": ["Stop working", "Keep working and finish handover",
                         "Take customer data", "Avoid HR"],
             "correct": [1],
             "explanation": "You must keep working and finish handover."},
            {"text": "Before your last day, customer data must be:",
             "options": ["Given back or destroyed", "Copied to your phone",
                         "Kept with you", "Given to a friend"],
             "correct": [0],
             "explanation": "Give back or destroy all customer data."},
            {"text": "What happens if you leave without notice?",
             "options": ["Nothing", "It is a policy violation and money may be recovered",
                         "You get a bonus", "You get a holiday"],
             "correct": [1],
             "explanation": "Leaving without notice is a violation and money can be recovered."},
        ],
    },
    # ------------------------------------------------------------------ PIP
    {
        "code": "pip",
        "title": "Performance Improvement Plan (PIP)",
        "category": "Employment terms",
        "version": "2.0",
        "frequency": "annual",
        "pass_mark": 80,
        "n_questions": 5,
        "summary": "How the 3-month improvement plan works: targets, weekly reviews, "
                   "support and the result.",
        "body": [
            {"h": "Purpose",
             "p": "A Performance Improvement Plan (PIP) gives an employee a clear and "
                  "fair chance to improve, with support."},
            {"h": "Duration",
             "p": "A PIP runs for 3 months, unless HR extends it in writing."},
            {"h": "Targets",
             "p": "The PIP starts with written targets, clear success points and a review "
                  "plan agreed with you."},
            {"h": "Reviews",
             "p": "Your Team Leader reviews your progress every week. Feedback and support "
                  "are written down."},
            {"h": "Support",
             "p": "Support can include coaching, training, call reviews and a changed work "
                  "list."},
            {"h": "Outcome",
             "p": "If you meet the targets, the PIP closes successfully. If not, the "
                  "result may be an extension or exit as per policy."},
        ],
        "dos": [
            "Attend every weekly review.",
            "Work on the agreed targets.",
            "Ask for the support or training you need.",
            "Tell your Team Leader about anything that blocks your work.",
            "Keep your PIP details private.",
        ],
        "donts": [
            "Do not hide work problems.",
            "Do not skip reviews or work days.",
            "Do not blame colleagues or customers.",
            "Do not share PIP details with the team.",
            "Do not think the PIP ends without a review.",
        ],
        "questions": [
            {"text": "How long is a PIP?",
             "options": ["1 month", "3 months", "6 months", "1 year"],
             "correct": [1],
             "explanation": "A PIP runs for 3 months."},
            {"text": "A PIP starts with:",
             "options": ["Only a verbal warning", "Written targets and a review plan",
                         "Immediate termination", "A salary cut"],
             "correct": [1],
             "explanation": "A PIP starts with written targets and a review plan."},
            {"text": "How often is your progress checked in a PIP?",
             "options": ["Once a year", "Every week", "Never", "Only at the end"],
             "correct": [1],
             "explanation": "Progress is checked every week."},
            {"text": "What help can you get during a PIP?",
             "options": ["Training and coaching", "Nothing", "Extra salary", "A new phone"],
             "correct": [0],
             "explanation": "Coaching and training are part of the support."},
            {"text": "If you meet the PIP targets:",
             "options": ["The PIP closes successfully", "It runs forever",
                         "Your salary is cut", "You are terminated"],
             "correct": [0],
             "explanation": "Meeting the targets closes the PIP successfully."},
            {"text": "If you do not meet the targets, what may happen?",
             "options": ["Extension or exit as per policy", "A promotion",
                         "A bonus", "Nothing at all"],
             "correct": [0],
             "explanation": "The result may be an extension or exit as per policy."},
        ],
    },
]
