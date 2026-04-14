import os
import time
from dotenv import load_dotenv
from openai import OpenAI, RateLimitError

load_dotenv()

_client = None

MAX_RETRIES = 5
BASE_DELAY = 10


def get_client() -> OpenAI:
    global _client
    if _client is None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment. Copy .env.example to .env and add your key.")
        _client = OpenAI(api_key=api_key)
    return _client


def generate(
    system_instruction: str,
    user_prompt: str,
    model: str = "gpt-4o-mini",
    temperature: float = 0.3,
) -> str:
    client = get_client()

    for attempt in range(MAX_RETRIES):
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_instruction},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=temperature,
                max_tokens=1024,
            )
            return response.choices[0].message.content
        except RateLimitError:
            delay = BASE_DELAY * (2 ** attempt)
            print(f"    Rate limited. Waiting {delay}s before retry {attempt + 1}/{MAX_RETRIES}...")
            time.sleep(delay)

    raise RuntimeError(f"Failed after {MAX_RETRIES} retries due to rate limiting.")
