SCENARIOS = [
    {
        "id": 1,
        "intent": "Request time off",
        "facts": [
            "Requesting 3 days off from December 20-22",
            "Reason is a family event",
            "All tasks have been delegated to Sarah",
        ],
        "tone": "formal",
        "reference_email": """Subject: Time Off Request — December 20–22

Dear Manager,

I am writing to formally request three days of leave from December 20 through December 22 to attend a family event. I have coordinated with Sarah, who has kindly agreed to cover my responsibilities during my absence.

All pending tasks and deliverables have been handed off, and I have ensured there will be no disruption to our team's workflow. Please let me know if you need any additional information to process this request.

Thank you for your consideration.

Best regards,
[Your Name]""",
    },
    {
        "id": 2,
        "intent": "Follow up after job interview",
        "facts": [
            "Enjoyed discussing the Machine Learning Engineer role",
            "Has 5 years of relevant experience",
            "Available to start in January",
        ],
        "tone": "formal",
        "reference_email": """Subject: Thank You — Machine Learning Engineer Interview

Dear Hiring Manager,

Thank you for taking the time to meet with me today. I thoroughly enjoyed our conversation about the Machine Learning Engineer role and the exciting challenges your team is tackling.

With five years of experience in the field, I am confident I can contribute meaningfully to your initiatives. I wanted to reiterate that I am available to start as early as January, should I be selected for the position.

Please do not hesitate to reach out if you require any additional information. I look forward to hearing from you.

Best regards,
[Your Name]""",
    },
    {
        "id": 3,
        "intent": "Apologize for missed deadline",
        "facts": [
            "The quarterly report was due last Friday",
            "The data source experienced an outage",
            "Will deliver the completed report by Tuesday",
        ],
        "tone": "empathetic",
        "reference_email": """Subject: Apology — Delayed Quarterly Report

Hi,

I want to sincerely apologize for not delivering the quarterly report by last Friday's deadline. I understand this may have caused inconvenience for the team's planning.

Unfortunately, our primary data source experienced an unexpected outage, which prevented me from completing the analysis on time. I take full responsibility for not communicating this delay sooner.

I am working diligently to finalize the report and will have it in your hands by Tuesday. Thank you for your patience and understanding.

Warm regards,
[Your Name]""",
    },
    {
        "id": 4,
        "intent": "Invite team to Friday happy hour",
        "facts": [
            "Event is at 5pm at The Tavern downtown",
            "Appetizers are covered by the company",
            "Plus-ones are welcome",
        ],
        "tone": "casual",
        "reference_email": """Subject: Friday Happy Hour — You're Invited!

Hey team!

We're doing a happy hour this Friday at 5pm at The Tavern downtown. Appetizers are on the company, so come hungry!

Feel free to bring a plus-one — the more the merrier. It'll be a great chance to unwind after a busy week.

Hope to see you all there!

Cheers,
[Your Name]""",
    },
    {
        "id": 5,
        "intent": "Escalate a production outage",
        "facts": [
            "Payment processing service has been down since 2am",
            "Approximately 1,200 customers are affected",
            "Need VP approval to deploy an emergency hotfix",
        ],
        "tone": "urgent",
        "reference_email": """Subject: URGENT: Payment Service Outage — VP Approval Needed for Hotfix

Team,

Our payment processing service has been down since 2:00 AM, impacting approximately 1,200 customers. Transactions are failing and this is escalating rapidly.

We have identified a fix and need VP approval to deploy an emergency hotfix immediately. Every hour of delay increases customer impact and revenue loss.

Please respond or join the incident bridge as soon as possible.

Regards,
[Your Name]""",
    },
    {
        "id": 6,
        "intent": "Decline a vendor proposal",
        "facts": [
            "Appreciated the product demonstration",
            "Current budget constraints prevent moving forward this quarter",
            "Open to revisiting the proposal in Q3",
        ],
        "tone": "formal",
        "reference_email": """Subject: Re: Partnership Proposal — Decision Update

Dear Vendor Team,

Thank you for the thorough product demonstration. Your solution is impressive and clearly addresses several of our operational needs.

After careful consideration, we have determined that our current budget constraints do not allow us to move forward with this partnership this quarter. However, we remain genuinely interested and would welcome the opportunity to revisit this proposal in Q3 when our budget cycle resets.

We appreciate your time and look forward to a potential collaboration in the future.

Best regards,
[Your Name]""",
    },
    {
        "id": 7,
        "intent": "Request feedback on a document",
        "facts": [
            "Attached the Q3 strategy draft for review",
            "Specifically need input on the budget allocation section",
            "Feedback deadline is Thursday end of day",
        ],
        "tone": "casual",
        "reference_email": """Subject: Quick Favor — Eyes on the Q3 Strategy Draft?

Hey,

I just attached the Q3 strategy draft and would love your thoughts on it. I'm mostly looking for input on the budget allocation section — want to make sure the numbers make sense before we present it.

If you could get your feedback to me by end of day Thursday, that would be awesome. No need to go line by line — just the big-picture stuff is great.

Thanks a bunch!

[Your Name]""",
    },
    {
        "id": 8,
        "intent": "Notify customers of a price increase",
        "facts": [
            "New pricing takes effect March 1",
            "Prices are increasing by 12%",
            "Improvements include enhanced features and faster support",
            "Loyal customers receive a 5% discount",
        ],
        "tone": "empathetic",
        "reference_email": """Subject: Important Update to Our Pricing

Dear Valued Customer,

I'm writing to let you know about an upcoming change to our pricing. Effective March 1, our prices will increase by 12%.

I understand that price changes are never easy to hear. We've made this decision to support significant improvements, including enhanced product features and faster customer support response times. Our goal is to continue delivering the quality you deserve.

As a valued long-term customer, we'd like to offer you an exclusive 5% loyalty discount to ease this transition. Our team is here to answer any questions you may have.

Thank you for your continued trust in us.

Warmly,
[Your Name]""",
    },
    {
        "id": 9,
        "intent": "Report a security incident to leadership",
        "facts": [
            "Unauthorized access was detected on Monday morning",
            "Three employee accounts were compromised",
            "Passwords have been reset and a full audit is in progress",
        ],
        "tone": "urgent",
        "reference_email": """Subject: SECURITY ALERT: Unauthorized Access Detected — Immediate Update

Leadership Team,

I am reporting a security incident that requires your immediate attention. On Monday morning, our monitoring systems detected unauthorized access to our network.

Three employee accounts were compromised. We have already reset all affected passwords and initiated a comprehensive security audit to determine the full scope of the breach.

I will provide a detailed incident report within 24 hours. In the meantime, please direct any concerns to the security team.

Regards,
[Your Name]""",
    },
    {
        "id": 10,
        "intent": "Thank a mentor for career guidance",
        "facts": [
            "Recently promoted to Senior Engineer",
            "Mentor's advice on system design was pivotal",
            "Wants to stay in touch and continue the relationship",
        ],
        "tone": "casual",
        "reference_email": """Subject: A Big Thank You!

Hey,

I just wanted to reach out and say a huge thank you. I recently got promoted to Senior Engineer, and I honestly couldn't have done it without your guidance.

Your advice on system design completely changed how I approach problems — it was a real turning point for me. I'm so grateful for the time you've invested in my growth.

I'd love to stay in touch and keep learning from you. Let's grab coffee sometime soon!

Thanks again,
[Your Name]""",
    },
]
