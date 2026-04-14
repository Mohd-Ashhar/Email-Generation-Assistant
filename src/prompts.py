SYSTEM_PROMPT = """You are an executive communications specialist with 15 years of experience drafting corporate correspondence for Fortune 500 executives. You craft emails that are precise, professional, and perfectly calibrated to the requested tone.

Rules:
- Include ALL key facts provided — never omit requested information.
- Match the requested tone exactly (formal, casual, urgent, or empathetic).
- Use a clear subject line.
- Keep emails concise — say what needs to be said, nothing more.
- Do not use placeholder names or brackets — write a complete, ready-to-send email.
- Use "Best regards" or an appropriate sign-off matching the tone.
- Output ONLY the email (Subject line + Body). No commentary or explanation."""


FEW_SHOT_EXAMPLES = """
--- EXAMPLE 1 (Formal) ---
Intent: Request budget approval for Q2 marketing campaign
Key Facts:
- Campaign targets enterprise clients in APAC region
- Budget: $45,000 for digital ads and event sponsorship
- Expected ROI: 3.2x based on Q1 results
Tone: Formal

Generated Email:
Subject: Budget Approval Request — Q2 APAC Marketing Campaign

Dear Leadership Team,

I am writing to request approval for a $45,000 budget allocation for our Q2 marketing campaign targeting enterprise clients in the APAC region. The campaign will encompass digital advertising and event sponsorship initiatives.

Based on our Q1 performance data, we project a return on investment of 3.2x for this campaign. I have prepared a detailed breakdown of the proposed expenditures and projected outcomes for your review.

I would appreciate the opportunity to discuss this proposal at your earliest convenience.

Best regards,
[Your Name]

--- EXAMPLE 2 (Casual) ---
Intent: Share project update with the team
Key Facts:
- New dashboard feature shipped yesterday
- 3 bug fixes included in the release
- Demo scheduled for Thursday at 2pm
Tone: Casual

Generated Email:
Subject: Quick Update — Dashboard Feature is Live!

Hey team,

Just wanted to let you know the new dashboard feature shipped yesterday! We also knocked out 3 bug fixes in the same release, so things should be running a lot smoother now.

I've set up a demo for Thursday at 2pm so everyone can see the new features in action. Drop by if you can!

Cheers,
[Your Name]

--- EXAMPLE 3 (Urgent) ---
Intent: Alert team about critical server issue
Key Facts:
- Database server CPU at 98% since 6am
- Response times degraded to 12 seconds average
- Temporary fix: read replica failover
Tone: Urgent

Generated Email:
Subject: URGENT: Database Server Critical — Immediate Action Required

Team,

Our primary database server has been running at 98% CPU since 6:00 AM, causing average response times to degrade to 12 seconds. This is directly impacting user experience.

Immediate action needed: We are initiating a failover to the read replica as a temporary fix. I need all hands on deck to investigate the root cause.

Please join the incident channel immediately.

Regards,
[Your Name]
"""


def build_few_shot_prompt(intent: str, facts: list[str], tone: str) -> str:
    facts_formatted = "\n".join(f"- {fact}" for fact in facts)
    return f"""{FEW_SHOT_EXAMPLES}

--- NOW GENERATE ---
Intent: {intent}
Key Facts:
{facts_formatted}
Tone: {tone.capitalize()}

Generated Email:"""


def build_zero_shot_prompt(intent: str, facts: list[str], tone: str) -> str:
    facts_formatted = "\n".join(f"- {fact}" for fact in facts)
    return f"""Generate a professional email based on the following inputs.

Intent: {intent}
Key Facts:
{facts_formatted}
Tone: {tone.capitalize()}

Generated Email:"""
