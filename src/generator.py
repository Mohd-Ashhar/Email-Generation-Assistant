from src.client import generate
from src.prompts import SYSTEM_PROMPT, build_few_shot_prompt, build_zero_shot_prompt

DEFAULT_MODEL = "gpt-4o-mini"


def generate_email(
    intent: str,
    facts: list[str],
    tone: str,
    approach: str = "few_shot",
    model: str = DEFAULT_MODEL,
) -> str:
    if approach == "few_shot":
        user_prompt = build_few_shot_prompt(intent, facts, tone)
    else:
        user_prompt = build_zero_shot_prompt(intent, facts, tone)

    return generate(
        system_instruction=SYSTEM_PROMPT,
        user_prompt=user_prompt,
        model=model,
        temperature=0.3,
    )
