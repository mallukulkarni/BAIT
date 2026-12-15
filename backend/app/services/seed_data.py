"""
Seed data — inserts default scenarios and lessons if they don't already exist.
Safe to call on every startup (idempotent).
"""
import json
from sqlalchemy.orm import Session
from app.models.models import SimulationScenario, LearningLesson


def seed_data(db: Session) -> None:
    _seed_scenarios(db)
    _seed_lessons(db)


def _seed_scenarios(db: Session) -> None:
    if db.query(SimulationScenario).count() > 0:
        return

    scenarios = [
        {
            "title": "Urgent Bank Account Alert",
            "category": "phishing",
            "description": "You receive an SMS claiming your bank account has been suspended.",
            "message_content": "Dear Customer, Your SBI account has been temporarily suspended due to suspicious activity. Click here to verify: http://192.168.1.1/sbi-verify immediately or your account will be closed within 24 hours. -SBI Security Team",
            "options": json.dumps([
                {"id": "a", "text": "Click the link to verify my account immediately", "is_correct": False, "explanation": "Never click links in unsolicited messages. Real banks never send IP-address links."},
                {"id": "b", "text": "Report as scam and call SBI on the official number", "is_correct": True, "explanation": "Correct. Always verify through the bank's official website or call center, never through links in SMS."},
                {"id": "c", "text": "Reply to the SMS asking for more details", "is_correct": False, "explanation": "Replying confirms your number is active and may invite further scam attempts."},
                {"id": "d", "text": "Ignore it completely without doing anything", "is_correct": False, "explanation": "Partially correct to ignore, but you should also report it to your bank and cybercrime.gov.in."},
            ]),
            "warning_signs": json.dumps([
                "IP address (192.168.1.1) used instead of a real domain name",
                "Urgency and threat of account closure within 24 hours",
                "Impersonation of SBI — a major Indian bank",
                "SMS from an unknown number, not an official bank short code",
            ]),
            "recommended_action": "Block the sender, do not click any links. Call SBI directly on 1800-11-2211 to check your account status. Report to cybercrime.gov.in.",
            "difficulty": "easy",
        },
        {
            "title": "Wrong UPI Transfer Request",
            "category": "upi",
            "description": "A stranger claims to have sent you money by mistake via UPI and asks you to return it.",
            "message_content": "Hi, I accidentally sent ₹5000 to your UPI ID by mistake. Please return it to 9876543210@paytm urgently. I am in trouble. God bless you! -Ramesh",
            "options": json.dumps([
                {"id": "a", "text": "Send ₹5000 back immediately to help them", "is_correct": False, "explanation": "This is a common UPI scam. No money was actually sent — or if it was, it was sent as a request, not a transfer."},
                {"id": "b", "text": "Check your UPI app for actual incoming payment, then contact your bank", "is_correct": True, "explanation": "Correct. Always verify through your bank or UPI app first. If a genuine mistake occurred, your bank can handle a reversal through official channels."},
                {"id": "c", "text": "Ask them to send a screenshot as proof first", "is_correct": False, "explanation": "Screenshots can be easily faked. Always check your own UPI app or bank statement."},
                {"id": "d", "text": "Block them — it is definitely a scam so ignore it", "is_correct": False, "explanation": "While skepticism is correct, always check your own account first before concluding either way."},
            ]),
            "warning_signs": json.dumps([
                "Emotional pressure ('I am in trouble', 'God bless you')",
                "Request to send money to an unverified UPI ID",
                "No official transaction reference number provided",
                "Urgency without giving you time to verify",
            ]),
            "recommended_action": "Check your own UPI app balance and transaction history. If no money was received, do not send anything. Report to your UPI provider.",
            "difficulty": "easy",
        },
        {
            "title": "KBC Lottery Winner",
            "category": "prize",
            "description": "You receive a message claiming you have won a prize in the KBC lottery.",
            "message_content": "CONGRATULATIONS! You have been selected as the lucky winner of ₹25 Lakh in KBC Lottery 2024. To claim your prize, deposit ₹2000 processing fee to: kbclottery2024@upi. Contact: lottery.kbc.india@gmail.com. Ref: KBC/2024/WIN/7823",
            "options": json.dumps([
                {"id": "a", "text": "Pay the ₹2000 fee to claim my ₹25 Lakh prize", "is_correct": False, "explanation": "This is a classic advance-fee scam. You will lose ₹2000 and receive nothing. KBC never contacts winners via random SMS or Gmail."},
                {"id": "b", "text": "Delete it — legitimate lotteries never require upfront payment", "is_correct": True, "explanation": "Correct. KBC (Kaun Banega Crorepati) does not run unsolicited lotteries. Legitimate prize wins never require you to pay fees first."},
                {"id": "c", "text": "Reply to the Gmail address to ask for more information", "is_correct": False, "explanation": "Replying engages the scammer. Legitimate organizations use official domain emails, not Gmail."},
                {"id": "d", "text": "Share this with friends so they can also claim prizes", "is_correct": False, "explanation": "Sharing a scam message could put your contacts at risk."},
            ]),
            "warning_signs": json.dumps([
                "Unsolicited prize claim — you never entered a lottery",
                "Requires upfront payment to 'release' winnings",
                "Gmail address used (not an official Sony/KBC domain)",
                "UPI ID for payment (legitimate organizations use bank transfers for large amounts)",
                "Random reference number to appear official",
            ]),
            "recommended_action": "Delete the message immediately. Do not pay any fees. Report to cybercrime.gov.in or call 1930.",
            "difficulty": "easy",
        },
        {
            "title": "Work-From-Home Job Offer",
            "category": "job",
            "description": "You receive a message offering a well-paying work-from-home job requiring a registration fee.",
            "message_content": "We found your resume on Naukri.com. You are selected for a Data Entry Work From Home position. Salary: ₹35,000/month. No experience needed. Flexible hours. To confirm your seat, pay ₹999 registration fee to HR@workfromhome.in@upi. Limited seats!",
            "options": json.dumps([
                {"id": "a", "text": "Pay ₹999 — the salary offered is too good to pass up", "is_correct": False, "explanation": "Legitimate employers NEVER charge job seekers a registration fee. This is a job scam."},
                {"id": "b", "text": "Reject it — real employers never charge candidates for jobs", "is_correct": True, "explanation": "Correct. Any job that requires you to pay first is a scam, regardless of the salary promised."},
                {"id": "c", "text": "Share your Aadhaar card to verify your identity first", "is_correct": False, "explanation": "Never share Aadhaar with unverified parties. This could enable identity theft."},
                {"id": "d", "text": "Ask a friend to verify the company before paying", "is_correct": False, "explanation": "Better than paying, but the fee requirement alone is a clear red flag. No verification is needed — the fee is the scam."},
            ]),
            "warning_signs": json.dumps([
                "Upfront registration fee required from the job seeker",
                "Vague job description: 'data entry', 'no experience needed'",
                "Unusually high salary for unspecified easy work",
                "Contact via personal UPI ID, not corporate payment",
                "Urgency: 'limited seats'",
            ]),
            "recommended_action": "Do not pay any fee. Legitimate jobs are free to apply for. Report the scam to naukri.com support and cybercrime.gov.in.",
            "difficulty": "medium",
        },
        {
            "title": "IT Department Email Deactivation",
            "category": "phishing",
            "description": "Your work email receives a message from 'IT Security' about account deactivation.",
            "message_content": "Subject: URGENT: Your email account will be deactivated in 2 hours\n\nDear User,\n\nOur IT Security team has detected multiple failed login attempts on your account. Your account will be DEACTIVATED unless you verify your identity within 2 hours.\n\nClick here to verify: http://secure-mail-verify.xyz/confirm?token=abc123\n\nIT Security Team",
            "options": json.dumps([
                {"id": "a", "text": "Click the link and enter credentials to avoid deactivation", "is_correct": False, "explanation": "This is a credential-harvesting phishing attack. The link leads to a fake page that steals your login details."},
                {"id": "b", "text": "Report as phishing and contact IT directly through official channels", "is_correct": True, "explanation": "Correct. Always contact IT support via official internal email or phone, never through links in suspicious emails."},
                {"id": "c", "text": "Forward to IT Security to check if it is genuine", "is_correct": False, "explanation": "Close, but better to call IT directly. Forwarding the phishing email could accidentally spread it."},
                {"id": "d", "text": "Reply asking for the IT officer's employee ID", "is_correct": False, "explanation": "Replying to phishing emails can reveal that your email is active, inviting more attacks."},
            ]),
            "warning_signs": json.dumps([
                "Suspicious domain (.xyz) — not your organization's email domain",
                "Extreme urgency: '2 hours before deactivation'",
                "Generic greeting: 'Dear User' instead of your name",
                "External link for internal IT verification (suspicious)",
                "Threat of immediate negative consequence",
            ]),
            "recommended_action": "Do not click the link. Mark as phishing in your email client. Contact your IT department directly by phone or their official email address.",
            "difficulty": "medium",
        },
        {
            "title": "Army Officer Romance Scam",
            "category": "social",
            "description": "A stranger claiming to be an Army officer connects with you and eventually asks for money.",
            "message_content": "Hello! I am Captain Vikram Singh, Indian Army, currently deployed in a UN mission. I found your profile and you seem like a wonderful person. I would love to be friends. I will be returning to India next month but I need ₹15,000 for documentation fees to process my travel paperwork. I will repay as soon as I land.",
            "options": json.dumps([
                {"id": "a", "text": "Send the money — he is an Army officer and needs help", "is_correct": False, "explanation": "This is a romance/social engineering scam. Scammers impersonate authority figures to build trust before requesting money."},
                {"id": "b", "text": "Block and report — military personnel have official travel channels", "is_correct": True, "explanation": "Correct. Indian Army officers have official channels for travel documents. Anyone asking strangers online for travel money is running a scam."},
                {"id": "c", "text": "Request a video call first to verify identity", "is_correct": False, "explanation": "Scammers can use fake videos or deepfakes. A video call does not guarantee the person is genuine. The money request is already a red flag."},
                {"id": "d", "text": "Send a smaller amount to test if they are genuine", "is_correct": False, "explanation": "Sending any amount confirms you are a target. The scammer will then find reasons to request more."},
            ]),
            "warning_signs": json.dumps([
                "Unsolicited contact from an unknown person claiming authority status",
                "Rapid emotional connection with a stranger",
                "Financial request from someone you have never met in person",
                "Implausible story requiring urgent money transfer",
                "Cannot meet in person due to 'deployment' or similar excuse",
            ]),
            "recommended_action": "Block and report the account on the platform where you were contacted. Never send money to someone you have only met online. Report to cybercrime.gov.in.",
            "difficulty": "medium",
        },
        {
            "title": "Suspicious Amazon Offer Link",
            "category": "url",
            "description": "You receive a link on WhatsApp claiming to be an Amazon offer for a free iPhone.",
            "message_content": "🎁 Amazon Special Offer! Get iPhone 15 FREE on completing a survey! Only 50 left!\n\nClaim here: http://amazon-offers-india.xyz/deal/iphone15-free-survey\n\nShare with 10 friends to unlock the offer!",
            "options": json.dumps([
                {"id": "a", "text": "Click the link — Amazon runs such offers regularly", "is_correct": False, "explanation": "Amazon's offers are always on amazon.in or the official app — never on .xyz domains. This is a phishing link."},
                {"id": "b", "text": "Do not click — the domain is not amazon.in and the offer is unrealistic", "is_correct": True, "explanation": "Correct. The domain 'amazon-offers-india.xyz' is not Amazon. Legitimate Amazon offers come from amazon.in. No company gives away iPhones for free surveys."},
                {"id": "c", "text": "Share with friends first, then click to see what happens", "is_correct": False, "explanation": "Sharing spreads the scam to your contacts. Never share links you have not verified."},
                {"id": "d", "text": "Complete the survey to get the free iPhone", "is_correct": False, "explanation": "The survey will collect your personal data (name, address, phone, bank details) and you will receive nothing."},
            ]),
            "warning_signs": json.dumps([
                "Domain is 'amazon-offers-india.xyz' — not amazon.in",
                "Too-good-to-be-true offer: free iPhone for a survey",
                "Urgency: 'only 50 left'",
                "Request to share with friends (viral spread tactic)",
                "Suspicious TLD (.xyz) often used in scam sites",
            ]),
            "recommended_action": "Do not click the link. If interested in Amazon offers, go directly to amazon.in through your browser. Report the link to Amazon customer support.",
            "difficulty": "medium",
        },
        {
            "title": "Paytm OTP Fraud Call",
            "category": "upi",
            "description": "You receive a call from someone claiming to be Paytm customer care asking for an OTP.",
            "message_content": "Caller: 'This is Paytm customer care. We have detected unauthorized access on your Paytm wallet. To secure your account, we need to verify your identity. Please share the 6-digit OTP you just received on your registered mobile number. Do not share with anyone else — only share with our verified team. My agent ID is PT-8543.'",
            "options": json.dumps([
                {"id": "a", "text": "Share the OTP since they called first and have an agent ID", "is_correct": False, "explanation": "OTPs are one-time passwords designed to protect YOU. No legitimate company will ever ask for your OTP over a call."},
                {"id": "b", "text": "Hang up — no legitimate company asks for OTPs over a call", "is_correct": True, "explanation": "Correct. OTP sharing is the primary UPI fraud mechanism. Paytm, NPCI, and all legitimate payment companies explicitly state they never ask for OTPs."},
                {"id": "c", "text": "Ask for their supervisor to verify before sharing", "is_correct": False, "explanation": "Scammers can easily impersonate supervisors too. The OTP request itself is the red flag — hang up."},
                {"id": "d", "text": "Check Paytm's website for the customer care number and call back", "is_correct": False, "explanation": "Better than sharing OTP, but if you already received an OTP you did not request, that means someone is trying to access your account. Change your password immediately."},
            ]),
            "warning_signs": json.dumps([
                "Caller asks for OTP — this is always a fraud indicator",
                "Urgency about account security to panic you into acting fast",
                "Agent ID provided to appear legitimate (easily faked)",
                "The phrase 'do not share with anyone else except our team' is a manipulation tactic",
                "Unsolicited call about account security",
            ]),
            "recommended_action": "Hang up immediately. Never share OTPs with anyone. If you are concerned, open the Paytm app directly and check your account. Call 0120-4456-456 (official Paytm number) only if needed.",
            "difficulty": "hard",
        },
        {
            "title": "Guaranteed Investment Returns",
            "category": "social",
            "description": "A WhatsApp group promises guaranteed 40% monthly returns through AI trading.",
            "message_content": "JOIN OUR EXCLUSIVE AI INVESTMENT GROUP 🤖📈\n\nWe made ₹2.3 Lakh profit in just 7 days using our AI trading algorithm!\n✅ Guaranteed 40% monthly returns\n✅ Minimum investment: ₹10,000\n✅ Daily profit screenshots available\n✅ 847 satisfied members\n✅ Withdraw anytime\n\nPay ₹10,000 joining fee to: profit.trading.ai@upi\nLimited to 50 members only!",
            "options": json.dumps([
                {"id": "a", "text": "Join — 40% monthly returns with proof from 847 members", "is_correct": False, "explanation": "No legitimate investment guarantees returns. 40% monthly returns (480% annually) is mathematically unsustainable and a classic Ponzi scheme indicator."},
                {"id": "b", "text": "Block — guaranteed returns are always a red flag, and the fee is suspicious", "is_correct": True, "explanation": "Correct. SEBI-registered investments cannot guarantee returns. 'Guaranteed returns' + 'join fee' = investment scam. Even Warren Buffett cannot guarantee 40% monthly returns."},
                {"id": "c", "text": "Invest a small ₹10,000 to test if it works before investing more", "is_correct": False, "explanation": "Initial small payouts are used to build trust (Ponzi mechanism). You may receive small returns early, but you will lose everything eventually."},
                {"id": "d", "text": "Ask to see the profit screenshots before deciding", "is_correct": False, "explanation": "Screenshots are easily fabricated. Scammers maintain fake 'proof' specifically to fool potential victims."},
            ]),
            "warning_signs": json.dumps([
                "Guaranteed returns — no legitimate investment can guarantee this",
                "Unrealistic returns (40% monthly = 480% annually)",
                "Upfront joining fee required",
                "Urgency and exclusivity ('only 50 members')",
                "Unregistered operation (no SEBI registration mentioned)",
                "Payment to personal UPI ID, not corporate account",
            ]),
            "recommended_action": "Block and report. If you have already invested, contact cybercrime.gov.in immediately and call 1930. Only invest through SEBI-registered intermediaries.",
            "difficulty": "hard",
        },
        {
            "title": "TRAI Disconnection Threat",
            "category": "social",
            "description": "You receive an automated call threatening to disconnect your mobile number for illegal activity.",
            "message_content": "Automated Voice: 'This is an important message from TRAI — Telecom Regulatory Authority of India. Your mobile number has been flagged for sending illegal messages and will be PERMANENTLY DISCONNECTED in 2 hours unless you cooperate with our investigation. Press 1 to speak with a TRAI officer immediately. Failure to respond will result in legal action and arrest.'",
            "options": json.dumps([
                {"id": "a", "text": "Press 1 to speak with the officer and explain yourself", "is_correct": False, "explanation": "Pressing 1 connects you to a scammer. They will impersonate an officer and attempt to extract money, Aadhaar details, or banking information."},
                {"id": "b", "text": "Hang up — TRAI does not call individuals to threaten disconnection", "is_correct": True, "explanation": "Correct. TRAI communicates through official notices — not automated calls. This is a classic government impersonation scam designed to cause panic."},
                {"id": "c", "text": "Share your Aadhaar to prove your identity and cooperate", "is_correct": False, "explanation": "Scammers want your Aadhaar for identity theft. Sharing it would cause serious harm beyond the initial scam."},
                {"id": "d", "text": "Call back the number to verify if it is genuine", "is_correct": False, "explanation": "Calling back may connect you directly to the scammers. Look up TRAI's official number independently if you have concerns."},
            ]),
            "warning_signs": json.dumps([
                "Government agencies do not call individuals with automated threats",
                "Threat of immediate arrest or disconnection to create panic",
                "No specific case reference or official documentation",
                "Request to press a key on an automated call (vishing)",
                "TRAI does not have the authority to arrest people — that is the police's role",
            ]),
            "recommended_action": "Hang up immediately. File a complaint at cybercrime.gov.in or call 1930. You can also report the number on TRAI's DND app.",
            "difficulty": "hard",
        },
    ]

    for s in scenarios:
        db.add(SimulationScenario(**s))
    db.commit()


def _seed_lessons(db: Session) -> None:
    if db.query(LearningLesson).count() > 0:
        return

    lessons = [
        {
            "title": "Recognizing Phishing Messages",
            "category": "phishing",
            "content": (
                "Phishing is an attempt by scammers to steal your personal information — like passwords, OTPs, and banking details — "
                "by pretending to be a trustworthy organization. Phishing messages arrive via SMS, email, WhatsApp, or social media. "
                "They often look convincing because scammers copy the logos, colors, and language of real banks and companies.\n\n"
                "The key difference is that real banks and organizations will NEVER ask you to share your password, OTP, PIN, or CVV "
                "through any message or phone call. If you receive such a request, it is a phishing attempt regardless of how official it looks.\n\n"
                "Common phishing triggers include: your account being suspended, a package delivery issue, a prize notification, "
                "or an 'urgent security alert'. These are designed to make you act quickly without thinking."
            ),
            "warning_signs": json.dumps([
                "Requests for OTP, password, PIN, or CVV",
                "Threats of account suspension or legal action",
                "Links with suspicious domains (not the official bank website)",
                "Generic greetings like 'Dear Customer' instead of your name",
                "Grammatical errors or unusual formatting",
                "Messages from unknown numbers claiming to be banks",
            ]),
            "recommended_actions": json.dumps([
                "Never share OTP, password, or PIN with anyone — including people claiming to be bank staff",
                "Contact your bank directly using the number on the back of your card",
                "Do not click links in unexpected messages — go to the website directly",
                "Report phishing messages to cybercrime.gov.in",
            ]),
            "practical_example": (
                "You receive: 'Your HDFC account will be blocked. Click http://hdfc-secure-verify.xyz to update KYC.'\n"
                "Red flags: 'hdfc-secure-verify.xyz' is NOT hdfc.com. The message creates urgency. Your bank will never send KYC update requests via SMS links."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "Your bank sends an SMS asking you to click a link and enter your OTP to prevent account suspension. What should you do?",
                    "options": [
                        {"text": "Click the link and enter the OTP quickly to save your account", "is_correct": False},
                        {"text": "Ignore the SMS and call your bank's official number to check", "is_correct": True},
                        {"text": "Forward the SMS to your bank's email", "is_correct": False},
                        {"text": "Reply to the SMS with your account number for verification", "is_correct": False},
                    ],
                },
                {
                    "question": "Which of these is a reliable way to spot a phishing message?",
                    "options": [
                        {"text": "The message uses your bank's official logo", "is_correct": False},
                        {"text": "The message asks for your password or OTP", "is_correct": True},
                        {"text": "The message arrives on WhatsApp", "is_correct": False},
                        {"text": "The message mentions your account number", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "beginner",
            "estimated_minutes": 10,
        },
        {
            "title": "Safe UPI Transactions",
            "category": "payment_safety",
            "content": (
                "UPI (Unified Payments Interface) has made digital payments fast and convenient — but it has also created new opportunities for fraud. "
                "The most important rule of UPI safety is: you never need to enter your UPI PIN to RECEIVE money. "
                "Your PIN is only needed to SEND money. If someone asks you to enter your PIN to 'accept' a payment, they are stealing from you.\n\n"
                "Scammers also use 'collect requests' — a UPI feature that lets someone request money from you. "
                "If you approve a collect request, money leaves your account. Always read the screen carefully before entering your PIN.\n\n"
                "Another common scam involves the 'wrong transfer' trick: a stranger claims to have accidentally sent you money "
                "and asks you to return it. They may not have sent anything at all — or they may reverse the original transfer after you send 'their' money back."
            ),
            "warning_signs": json.dumps([
                "Someone asks you to enter your UPI PIN to 'receive' money",
                "You receive a UPI collect request from an unknown person",
                "A stranger claims to have sent money by mistake and pressures you to return it",
                "Payment requests with large amounts from unknown contacts",
                "QR codes shared via WhatsApp by strangers for 'payments'",
            ]),
            "recommended_actions": json.dumps([
                "Never share your UPI PIN with anyone, including customer support",
                "Always read the screen before approving any UPI request",
                "Verify 'wrong transfer' claims by checking your own bank statement first",
                "Contact your bank if a genuine mistake occurs — they can facilitate a reversal",
                "Enable transaction limits on your UPI app for extra protection",
            ]),
            "practical_example": (
                "Someone sends you a QR code on WhatsApp and says: 'Scan this to receive your refund of ₹2000.'\n"
                "Reality: Scanning this QR code will create a payment FROM you, not to you. "
                "QR codes are used to pay, not to receive. Do not scan QR codes from strangers."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "A customer support agent says you need to enter your UPI PIN to receive your refund. What should you do?",
                    "options": [
                        {"text": "Enter the PIN to get the refund", "is_correct": False},
                        {"text": "Hang up — UPI PIN is only needed to send money, never to receive", "is_correct": True},
                        {"text": "Ask for a different payment method", "is_correct": False},
                        {"text": "Share your UPI ID so they can send directly", "is_correct": False},
                    ],
                },
                {
                    "question": "A stranger says they accidentally sent ₹3000 to your UPI ID and wants it back. What is the first step?",
                    "options": [
                        {"text": "Send ₹3000 back immediately to be helpful", "is_correct": False},
                        {"text": "Check your own bank statement or UPI app to see if any money was received", "is_correct": True},
                        {"text": "Ask for their bank details before sending", "is_correct": False},
                        {"text": "Ignore them", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "beginner",
            "estimated_minutes": 8,
        },
        {
            "title": "Identifying Suspicious URLs",
            "category": "url_awareness",
            "content": (
                "Every website has a URL (web address). Learning to read URLs is one of the most important digital safety skills. "
                "The key part of any URL is the domain name — the part just before the first single slash (/). "
                "For example, in 'https://sbi.co.in/home', the domain is 'sbi.co.in'. Everything before it (like 'https://') is the protocol, "
                "and everything after the first slash is the path.\n\n"
                "Scammers create fake websites with domains that look similar to real ones. Examples: "
                "'sbi-secure-login.com', 'amazon-india-offers.xyz', or 'hdfc.verify-account.net'. "
                "Notice that the real brand name is NOT the main domain — it appears before or after a dash or dot, "
                "making the actual domain something different.\n\n"
                "HTTPS (the padlock icon) means the connection is encrypted — it does NOT mean the website is safe or legitimate. "
                "Scam websites can and do use HTTPS. Always verify the actual domain name."
            ),
            "warning_signs": json.dumps([
                "Brand name followed by words like -secure, -verify, -login, -update",
                "IP address used as website address (e.g. http://192.168.1.1/bank)",
                "Unusual domain extensions like .xyz, .tk, .ml, .cf for banking/finance sites",
                "Very long URLs with many parameters",
                "Shortened URLs (bit.ly, tinyurl) in financial communications",
                "HTTP (not HTTPS) for banking or payment pages",
            ]),
            "recommended_actions": json.dumps([
                "Always check the domain carefully before entering any information",
                "Look for the exact official domain (e.g., sbi.co.in, not sbi-secure.com)",
                "Go to websites directly by typing the address — do not click links in messages",
                "Use a bookmark for frequently visited banking sites",
                "When in doubt, call the organization's official number instead",
            ]),
            "practical_example": (
                "Compare these URLs:\n"
                "SAFE: https://netbanking.hdfcbank.com/netbanking/\n"
                "SCAM: http://hdfcbank-secure-login.xyz/netbanking/\n\n"
                "In the scam URL: 'hdfcbank-secure-login' is the domain (not hdfc's official domain), "
                "'.xyz' is a suspicious extension, and 'http' means unencrypted connection."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "Which URL is safe to use for SBI internet banking?",
                    "options": [
                        {"text": "http://sbi-secure-banking.com/login", "is_correct": False},
                        {"text": "https://www.onlinesbi.sbi/", "is_correct": True},
                        {"text": "https://sbi.verify-account.net/", "is_correct": False},
                        {"text": "http://192.168.10.5/sbi/login", "is_correct": False},
                    ],
                },
                {
                    "question": "A website has a padlock icon (HTTPS). Does this mean the website is safe and legitimate?",
                    "options": [
                        {"text": "Yes, HTTPS always means the site is safe", "is_correct": False},
                        {"text": "No, HTTPS only means the connection is encrypted, not that the site is trustworthy", "is_correct": True},
                        {"text": "Yes, only banks can use HTTPS", "is_correct": False},
                        {"text": "Only if the padlock is green", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "intermediate",
            "estimated_minutes": 10,
        },
        {
            "title": "Spotting Fake Job Offers",
            "category": "social_engineering",
            "content": (
                "Job scams target people looking for employment, especially those seeking work-from-home opportunities. "
                "These scams promise high salaries for easy work but require you to pay a 'registration fee', 'training fee', or 'security deposit' before you can start. "
                "This fee is the scam — once paid, the 'employer' disappears.\n\n"
                "Fake job offers often arrive unsolicited via WhatsApp, SMS, or email, claiming your resume was found on a job portal. "
                "They use vague job titles like 'data entry operator' or 'online survey taker' and promise unrealistically high pay for minimal effort.\n\n"
                "Legitimate employers NEVER ask job seekers to pay money as part of the hiring process. "
                "If any job offer requires you to pay first, it is a scam — regardless of how convincing the offer looks."
            ),
            "warning_signs": json.dumps([
                "Any upfront payment required (registration, training, security deposit)",
                "Unsolicited job offer via WhatsApp or SMS",
                "Vague job role with no company name or verifiable details",
                "Unusually high salary for simple work",
                "Request for Aadhaar, PAN, or bank details early in the process",
                "Communication only via WhatsApp or personal email (no official company email)",
            ]),
            "recommended_actions": json.dumps([
                "Never pay to get a job — legitimate companies do not charge applicants",
                "Verify the company on official government databases or their official website",
                "Search the company name + 'scam' or 'fraud' online before proceeding",
                "Check the recruiter's email domain (gmail.com is a red flag for corporate recruiters)",
                "Report fake job offers to cybercrime.gov.in",
            ]),
            "practical_example": (
                "Message: 'We found your resume on Naukri. Selected for WFH Data Entry. ₹40,000/month. Pay ₹1500 registration fee to confirm your seat.'\n\n"
                "This is a scam because: (1) Legitimate companies do not charge candidates. (2) The salary is unrealistically high for data entry. "
                "(3) No company name or verifiable contact information is provided."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "A company offers you a WFH job at ₹35,000/month but asks for ₹999 registration. What should you do?",
                    "options": [
                        {"text": "Pay the ₹999 — it is a small amount for such a good salary", "is_correct": False},
                        {"text": "Reject the offer — legitimate employers never charge job seekers", "is_correct": True},
                        {"text": "Negotiate to reduce the registration fee", "is_correct": False},
                        {"text": "Pay and see what happens", "is_correct": False},
                    ],
                },
                {
                    "question": "Which of these is a reliable indicator that a job offer is legitimate?",
                    "options": [
                        {"text": "The message says the offer is from a 'reputed company'", "is_correct": False},
                        {"text": "They communicate from an official company email domain and require no payment", "is_correct": True},
                        {"text": "The salary offered is very high", "is_correct": False},
                        {"text": "They contacted you first via WhatsApp", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "beginner",
            "estimated_minutes": 8,
        },
        {
            "title": "Social Engineering Techniques",
            "category": "social_engineering",
            "content": (
                "Social engineering is the art of manipulating people psychologically to give up confidential information or take unsafe actions. "
                "Unlike technical hacking, it exploits human emotions: fear, urgency, greed, trust, and empathy.\n\n"
                "Common techniques include:\n"
                "Pretexting: Creating a believable story. Example: 'I am from your bank's fraud department.'\n"
                "Urgency: Making you act before you think. Example: 'Your account will be blocked in 10 minutes.'\n"
                "Authority: Impersonating officials. Example: 'This is the CBI calling.'\n"
                "Reciprocity: Giving you something small to create obligation. Example: Early investment payouts before the real steal.\n"
                "Scarcity: Creating fear of missing out. Example: 'Only 5 spots left in our investment group.'\n\n"
                "Awareness is your best defense. When you feel pressured to act quickly, take a pause. "
                "Legitimate organizations give you time to verify and think."
            ),
            "warning_signs": json.dumps([
                "Extreme urgency: 'Act now or face consequences'",
                "Authority impersonation: police, CBI, RBI, IT department",
                "Creating fear: arrest threats, account blocking, disconnection",
                "Creating greed: lottery wins, investment returns, job offers",
                "Requests for secrecy: 'Do not tell anyone about this call'",
                "Isolation: 'Do not discuss this with your family'",
            ]),
            "recommended_actions": json.dumps([
                "Pause before acting on any communication that creates strong emotion",
                "Verify independently — look up the organization's official contact",
                "Talk to a trusted family member or friend before making decisions",
                "No legitimate authority will threaten immediate arrest over a phone call",
                "Remember: fear and urgency are tools scammers use to bypass your judgment",
            ]),
            "practical_example": (
                "Call: 'This is Inspector Sharma from Cyber Crime Cell. Your number has been used for illegal activity. "
                "To avoid immediate arrest, cooperate with our investigation. Do not tell anyone — this is confidential. "
                "Pay ₹50,000 as bail to our officer's UPI ID.'\n\n"
                "This is a 'digital arrest' scam. Real police do not demand bail money over UPI. "
                "The secrecy demand ('do not tell anyone') is designed to prevent you from getting help."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "A caller claiming to be from CBI says you'll be arrested unless you pay ₹50,000 via UPI immediately. What should you do?",
                    "options": [
                        {"text": "Pay quickly to avoid arrest", "is_correct": False},
                        {"text": "Hang up — real law enforcement does not demand UPI payments", "is_correct": True},
                        {"text": "Ask for their badge number first, then pay", "is_correct": False},
                        {"text": "Stay on call and negotiate the amount", "is_correct": False},
                    ],
                },
                {
                    "question": "A scammer tells you: 'Do not tell your family about this — it is a confidential government matter.' Why do they say this?",
                    "options": [
                        {"text": "It is a genuine confidential investigation", "is_correct": False},
                        {"text": "To isolate you from people who might warn you it is a scam", "is_correct": True},
                        {"text": "Your family would misunderstand the situation", "is_correct": False},
                        {"text": "It is standard government procedure", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "intermediate",
            "estimated_minutes": 12,
        },
        {
            "title": "Password Security",
            "category": "data_protection",
            "content": (
                "Strong passwords are your first line of defense against unauthorized access to your accounts. "
                "A strong password is long (at least 12 characters), uses a mix of uppercase, lowercase, numbers, and symbols, "
                "and is unique to each account. Using the same password everywhere means one breach exposes all your accounts.\n\n"
                "Creating memorable strong passwords: Use a passphrase — a combination of random words. "
                "Example: 'BlueMango$Cloud72' is strong and memorable. Avoid personal information like your name, birthday, or pet's name — "
                "scammers can find these through social media.\n\n"
                "A password manager (like Bitwarden, which is free) can securely store unique passwords for all your accounts. "
                "Enable two-factor authentication (2FA) on important accounts — this adds a second layer of security even if your password is stolen."
            ),
            "warning_signs": json.dumps([
                "Using the same password across multiple sites",
                "Passwords shorter than 8 characters",
                "Passwords containing your name, birthday, or common words",
                "Writing passwords on paper near your computer",
                "Sharing passwords with others",
                "Not using 2FA on banking and email accounts",
            ]),
            "recommended_actions": json.dumps([
                "Use a unique password for every account",
                "Make passwords at least 12 characters long",
                "Enable two-factor authentication (2FA) on all important accounts",
                "Consider using a reputable password manager",
                "Never share passwords over phone, email, or messaging apps",
                "Change passwords immediately if you suspect a breach",
            ]),
            "practical_example": (
                "Weak password: 'Ramesh1990' (your name + birth year — easily guessed)\n"
                "Weak password: 'password123' (extremely common)\n"
                "Strong password: 'Coffee!River_42Blue' (long, mixed, memorable passphrase)\n\n"
                "If you use 'Ramesh1990' on your email, banking, and social media accounts, "
                "and one site is hacked, all your accounts are at risk simultaneously."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "Which password is the strongest?",
                    "options": [
                        {"text": "Ramesh2000", "is_correct": False},
                        {"text": "pass123", "is_correct": False},
                        {"text": "Mountain$Rain#47Blue", "is_correct": True},
                        {"text": "Ilovemyfamily", "is_correct": False},
                    ],
                },
                {
                    "question": "What does two-factor authentication (2FA) do?",
                    "options": [
                        {"text": "Makes your password twice as long", "is_correct": False},
                        {"text": "Requires a second verification step even if your password is known", "is_correct": True},
                        {"text": "Allows two people to share one account securely", "is_correct": False},
                        {"text": "Automatically changes your password every 2 days", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "beginner",
            "estimated_minutes": 10,
        },
        {
            "title": "OTP Safety Rules",
            "category": "payment_safety",
            "content": (
                "OTP (One-Time Password) is a temporary code sent to your registered mobile number to verify your identity. "
                "It is the last line of defense protecting your bank account and UPI transactions. "
                "The single most important rule: NEVER share your OTP with anyone.\n\n"
                "This rule has no exceptions. Your bank, UPI app, government departments, customer support agents, and even close contacts "
                "should never need your OTP. If anyone asks for your OTP — by phone, SMS, WhatsApp, or email — it is a fraud attempt.\n\n"
                "Why scammers need your OTP: They already have your account details but need OTP to complete a fraudulent transaction. "
                "Once you share the OTP, the transaction is instant and usually irreversible."
            ),
            "warning_signs": json.dumps([
                "Any caller or message asking for your OTP",
                "Receiving an OTP you did not request (someone is trying to access your account)",
                "Urgency: 'Share the OTP before it expires or your account will be locked'",
                "Request to forward an OTP received on your phone",
                "Screen-sharing request while someone 'helps' you with an OTP",
            ]),
            "recommended_actions": json.dumps([
                "NEVER share OTP with anyone — no legitimate service will ask",
                "If you receive an unexpected OTP, do not share it and change your password immediately",
                "Do not install remote-access apps (TeamViewer, AnyDesk) at someone's request",
                "Report OTP fraud attempts to your bank and cybercrime.gov.in",
                "Cover your phone screen when typing OTPs in public",
            ]),
            "practical_example": (
                "Call: 'Hello, I am from ICICI Bank fraud prevention. We noticed suspicious activity. "
                "I will send you an OTP to verify your account. Please share it with me.'\n\n"
                "What actually happens: The caller has already entered your account details on ICICI's website. "
                "ICICI sent you an OTP to complete a transaction the caller initiated. "
                "If you share the OTP, you authorize the fraudulent transaction."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "A caller from 'your bank' says they sent you an OTP and need you to read it to them to verify your account. What do you do?",
                    "options": [
                        {"text": "Read them the OTP to help verify your account", "is_correct": False},
                        {"text": "Hang up — no bank ever asks for your OTP over a call", "is_correct": True},
                        {"text": "Ask for their employee ID first, then share", "is_correct": False},
                        {"text": "Share only the first 3 digits", "is_correct": False},
                    ],
                },
                {
                    "question": "You receive an OTP on your phone that you did not request. What should you do?",
                    "options": [
                        {"text": "Ignore it — it is probably a mistake", "is_correct": False},
                        {"text": "Do not share it and consider changing your account password", "is_correct": True},
                        {"text": "Forward it to your bank to report", "is_correct": False},
                        {"text": "Delete it immediately", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "beginner",
            "estimated_minutes": 8,
        },
        {
            "title": "Protecting Personal Information",
            "category": "data_protection",
            "content": (
                "Your personal information — Aadhaar number, PAN card, phone number, address, date of birth — is valuable. "
                "Scammers use this information to steal your identity, open fake accounts in your name, take loans, or target you with more convincing scams.\n\n"
                "Oversharing on social media is a major risk. Your birthday, hometown, school, and family members' names "
                "can all be used to guess passwords, answer security questions, or build a profile for targeted fraud.\n\n"
                "Data breaches happen regularly — companies you have accounts with may leak your information. "
                "This is why using unique passwords (so one breach doesn't compromise everything) and enabling 2FA is so important."
            ),
            "warning_signs": json.dumps([
                "Requests for Aadhaar, PAN, or bank details from unverified sources",
                "Online forms asking for more information than necessary",
                "Websites without HTTPS for pages that collect personal data",
                "Apps requesting excessive permissions (contacts, camera, location)",
                "Sharing ID documents on WhatsApp with strangers",
            ]),
            "recommended_actions": json.dumps([
                "Share Aadhaar only with verified government and financial institutions",
                "Use masked Aadhaar (available on UIDAI website) when required",
                "Check what information is publicly visible on your social media profiles",
                "Be cautious about which apps you install and what permissions you grant",
                "Regularly check your credit score for unauthorized loans in your name",
            ]),
            "practical_example": (
                "A form on a shopping website asks for: Name, Phone, Email, Date of Birth, Aadhaar Number, and Mother's Name.\n\n"
                "A shopping site needs only Name, Email, Phone, and Address. "
                "Aadhaar and Mother's Name are not needed for shopping — this is suspicious data collection. "
                "Only share Aadhaar on government portals and regulated financial institutions."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "A new shopping app asks for your Aadhaar number during registration. What should you do?",
                    "options": [
                        {"text": "Provide it — the app needs to verify your identity", "is_correct": False},
                        {"text": "Do not provide it — shopping apps do not need Aadhaar", "is_correct": True},
                        {"text": "Provide only the last 4 digits", "is_correct": False},
                        {"text": "Provide it if the app has good reviews", "is_correct": False},
                    ],
                },
                {
                    "question": "Why is oversharing personal details on social media a security risk?",
                    "options": [
                        {"text": "It slows down your internet", "is_correct": False},
                        {"text": "Scammers can use public information to guess passwords or craft targeted scams", "is_correct": True},
                        {"text": "Social media companies sell your data to banks", "is_correct": False},
                        {"text": "It is not a risk — only banking details matter", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "intermediate",
            "estimated_minutes": 10,
        },
        {
            "title": "Safe Online Shopping",
            "category": "payment_safety",
            "content": (
                "Online shopping is convenient, but fake shopping websites and fraudulent sellers are common. "
                "Scammers create websites that look like legitimate stores, collect payment, and never deliver goods — "
                "or deliver counterfeit items. Social media advertisements often lead to these fake stores.\n\n"
                "Stick to established platforms (Amazon, Flipkart, Myntra) and their official apps. "
                "When trying a new seller, pay using a credit card or UPI with buyer protection rather than direct bank transfer. "
                "Be especially cautious of deals that seem too good to be true.\n\n"
                "After payment, always keep the order confirmation, transaction ID, and seller details. "
                "This information is essential if you need to file a complaint."
            ),
            "warning_signs": json.dumps([
                "Prices significantly lower than market rate for branded goods",
                "No customer reviews or all reviews look identical",
                "Website has only a WhatsApp number for contact (no email or phone)",
                "Pressure to pay via bank transfer rather than cards or UPI",
                "No clear return or refund policy",
                "Poorly designed website with grammatical errors",
            ]),
            "recommended_actions": json.dumps([
                "Buy from established, well-known e-commerce platforms",
                "Verify seller ratings and reviews before purchase",
                "Pay using methods with buyer protection (credit card, UPI on major apps)",
                "Avoid paying via direct bank transfer to unknown sellers",
                "Keep all purchase receipts and transaction records",
                "Report fraud at cybercrime.gov.in and initiate a chargeback with your bank",
            ]),
            "practical_example": (
                "Instagram ad: 'Brand new iPhone 15 Pro for ₹8,000! Limited stock! WhatsApp us to order: 9XXXXXXXXX'\n\n"
                "Red flags: iPhone 15 Pro retails for ₹1,34,900. No legitimate seller offers 94% discount. "
                "Contact only via WhatsApp means no traceable record. "
                "This is a non-delivery scam — you pay and receive nothing."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "You see a Facebook ad for branded sneakers at 90% off. The seller only accepts bank transfers. What should you do?",
                    "options": [
                        {"text": "Transfer money quickly before the offer ends", "is_correct": False},
                        {"text": "Avoid — 90% discounts on brands and cash-only payments are major red flags", "is_correct": True},
                        {"text": "Pay half upfront and half on delivery", "is_correct": False},
                        {"text": "Search for the same product on Google first", "is_correct": False},
                    ],
                },
                {
                    "question": "Which payment method offers the best protection when shopping from a new online store?",
                    "options": [
                        {"text": "Direct bank transfer (NEFT/IMPS)", "is_correct": False},
                        {"text": "Credit card or UPI through established apps", "is_correct": True},
                        {"text": "Cash on delivery is always safest", "is_correct": False},
                        {"text": "Cryptocurrency for privacy", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "beginner",
            "estimated_minutes": 10,
        },
        {
            "title": "Banking Impersonation Scams",
            "category": "phishing",
            "content": (
                "Banking impersonation scams involve criminals pretending to be from your bank's fraud prevention team, "
                "customer care, or security department. These scammers know your name, partial account details, "
                "and recent transaction amounts — information obtained from data breaches or social engineering — "
                "to make their calls seem credible.\n\n"
                "The conversation typically follows a pattern: They alert you to 'suspicious activity' on your account, "
                "create urgency, then ask you to verify your identity by sharing an OTP, downloading a remote-access app, "
                "or 'temporarily transferring' funds to a 'safe account'. There is no safe account — it is theirs.\n\n"
                "Remember: Your bank already knows your details. They will never need you to verify your OTP to them."
            ),
            "warning_signs": json.dumps([
                "Caller alerts you to 'suspicious activity' and offers to 'help secure' your account",
                "Request for OTP 'to verify your identity'",
                "Request to install AnyDesk, TeamViewer, or similar remote-access apps",
                "Asking you to transfer money to a 'safe' account",
                "Telling you not to visit the bank branch in person",
                "Creating extreme urgency about immediate account compromise",
            ]),
            "recommended_actions": json.dumps([
                "Hang up on suspicious calls claiming to be from your bank",
                "Call your bank back using the number printed on your card or the bank's official website",
                "Never install remote-access apps at someone's request",
                "Never transfer money to a 'safe account' recommended by a caller",
                "Visit your bank branch in person if you are genuinely concerned",
            ]),
            "practical_example": (
                "Call: 'Hello, I am Priya from HDFC fraud prevention. We detected a ₹45,000 transaction from your account in Delhi. "
                "Did you authorize this? [You say no] We are blocking your card. Please share the OTP we just sent to confirm it is you.'\n\n"
                "What is actually happening: The fraudster already initiated a transaction using your card details. "
                "They need your OTP to complete it. The 'fraud detection' story is a cover."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "A caller from 'ICICI Bank' warns of suspicious activity and asks you to install AnyDesk for 'remote account protection'. What should you do?",
                    "options": [
                        {"text": "Install it to help the bank protect your account", "is_correct": False},
                        {"text": "Hang up — banks never ask customers to install remote-access software", "is_correct": True},
                        {"text": "Ask for their employee ID before installing", "is_correct": False},
                        {"text": "Install it on an old phone to be safe", "is_correct": False},
                    ],
                },
                {
                    "question": "A caller says your account has been compromised and you must immediately transfer your balance to a 'secure RBI account' they will provide. What is this?",
                    "options": [
                        {"text": "A legitimate RBI emergency procedure", "is_correct": False},
                        {"text": "A scam — RBI does not hold individual accounts and no legitimate entity demands immediate transfers", "is_correct": True},
                        {"text": "A bank security measure you should comply with", "is_correct": False},
                        {"text": "Possibly legitimate if they give you an official-sounding reference number", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "intermediate",
            "estimated_minutes": 10,
        },
        {
            "title": "Social Media Safety",
            "category": "data_protection",
            "content": (
                "Social media platforms are fertile ground for scammers. Common threats include: "
                "fake friend requests from cloned accounts (to gather information or run scams), "
                "romance scams where scammers build relationships to request money, "
                "fake giveaways requiring you to share posts and provide contact details, "
                "and impersonation of friends or family members in distress.\n\n"
                "Check your privacy settings regularly. Information visible to 'Friends of Friends' or 'Everyone' "
                "— including your phone number, location, workplace, and family connections — can be used against you.\n\n"
                "Account hacking: if a friend's account contacts you asking for money or personal information, "
                "always verify through a different channel (phone call, in-person) before responding."
            ),
            "warning_signs": json.dumps([
                "Friend request from someone you are already connected with (cloned account)",
                "New connection who quickly becomes close and then asks for money or favors",
                "Giveaway posts requiring you to share content and provide contact details",
                "Messages from 'friends' asking for money due to an emergency",
                "Requests to verify your account by clicking a link",
                "DMs offering modeling, influencer, or brand ambassador roles requiring upfront fees",
            ]),
            "recommended_actions": json.dumps([
                "Set social media profiles to private or 'Friends only'",
                "Remove phone number and personal address from public profiles",
                "Verify friend requests by messaging the original account through a different channel",
                "If a 'friend' asks for money via social media, call them directly to verify",
                "Enable login alerts on your social media accounts",
                "Report fake accounts and scam posts using the platform's report feature",
            ]),
            "practical_example": (
                "You receive a Facebook message from your cousin: 'I am stuck in Chennai. My wallet was stolen. "
                "Please send ₹5000 to this number urgently. I will repay when I return.'\n\n"
                "Before sending anything: Call your cousin directly. Their account may have been hacked. "
                "This is the 'stranded friend/family' scam — account taken over to solicit money from contacts."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "You receive a friend request from someone you are already connected with on Facebook. What should you do?",
                    "options": [
                        {"text": "Accept it — they must have made a second account", "is_correct": False},
                        {"text": "Decline and inform your friend their account may have been cloned", "is_correct": True},
                        {"text": "Accept and wait to see what they want", "is_correct": False},
                        {"text": "Ignore the request", "is_correct": False},
                    ],
                },
                {
                    "question": "A Facebook friend messages you urgently asking for ₹3000 — they say they are stranded. What is the best first step?",
                    "options": [
                        {"text": "Send the money immediately — they are your friend", "is_correct": False},
                        {"text": "Call your friend on their phone number to verify before sending anything", "is_correct": True},
                        {"text": "Ask them to send a selfie to confirm identity", "is_correct": False},
                        {"text": "Send half the amount as a test", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "beginner",
            "estimated_minutes": 10,
        },
        {
            "title": "Prize and Lottery Scams",
            "category": "phishing",
            "content": (
                "Prize scams exploit one of the most powerful human emotions: the desire for an unexpected windfall. "
                "They take many forms — winning a lottery you never entered, being 'selected' for a company promotion, "
                "or receiving a 'gift' from a large corporation or international charity.\n\n"
                "The universal mechanism: you are told you have won something valuable, but to claim it, "
                "you must pay a small fee (processing, tax, shipping, legal). Once paid, more fees appear — "
                "or the scammer disappears entirely. The prize never exists.\n\n"
                "Legitimate lotteries deduct taxes from winnings — they never ask winners to pay taxes upfront. "
                "You cannot win a lottery you did not enter. Companies run official promotions through verified channels, "
                "not through random WhatsApp messages or SMS."
            ),
            "warning_signs": json.dumps([
                "You won a lottery or prize you never entered",
                "Required to pay an upfront fee to claim winnings",
                "Contact via Gmail or WhatsApp (not official company channels)",
                "Unusual urgency: 'Claim within 24 hours or prize is forfeited'",
                "Request to keep the win secret",
                "Requires bank details 'to transfer your prize money'",
            ]),
            "recommended_actions": json.dumps([
                "Delete any unsolicited prize notification",
                "Never pay fees to claim a prize — it is always a scam",
                "Verify through the company's official website (type the URL directly)",
                "Report to cybercrime.gov.in",
                "Inform family and friends so they are not targeted",
            ]),
            "practical_example": (
                "SMS: 'You are selected as winner of ₹10 Lakh Amazon Diwali Bumper. "
                "Claim at amazon-winner.xyz. Pay ₹1800 processing. Limited time.'\n\n"
                "Red flags: amazon-winner.xyz is not amazon.in. ₹1800 fee to claim ₹10 Lakh. "
                "SMS from unknown number. Urgency. Amazon does not run SMS lotteries."
            ),
            "quiz_questions": json.dumps([
                {
                    "question": "You receive a message saying you won ₹5 Lakh in a company lottery and need to pay ₹1500 in processing fees. What do you do?",
                    "options": [
                        {"text": "Pay the ₹1500 — it is small compared to ₹5 Lakh", "is_correct": False},
                        {"text": "Delete it — you cannot win a lottery you did not enter", "is_correct": True},
                        {"text": "Pay and ask for a receipt", "is_correct": False},
                        {"text": "Share your bank details so they can transfer the prize", "is_correct": False},
                    ],
                },
                {
                    "question": "A prize notification says 'Do not share this with anyone — keep it confidential.' Why?",
                    "options": [
                        {"text": "The prize is exclusive and others might try to claim it too", "is_correct": False},
                        {"text": "To prevent family or friends from warning you it is a scam", "is_correct": True},
                        {"text": "It is a standard company policy", "is_correct": False},
                        {"text": "Tax regulations require confidentiality", "is_correct": False},
                    ],
                },
            ]),
            "difficulty": "beginner",
            "estimated_minutes": 8,
        },
    ]

    for lesson in lessons:
        db.add(LearningLesson(**lesson))
    db.commit()
