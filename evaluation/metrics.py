import re
from src.client import generate

JUDGE_MODEL = "gpt-4o-mini"


def fact_recall(generated_email: str, facts: list[str]) -> float:
    """LLM-as-a-Judge: checks if each input fact is semantically present in the email."""
    if not facts:
        return 1.0

    recalled = 0
    for fact in facts:
        prompt = f"""You are an evaluation judge. Determine if the following email incorporates the given fact.
The fact does NOT need to appear verbatim — semantic equivalence counts.

EMAIL:
{generated_email}

FACT TO CHECK:
{fact}

Does the email incorporate this fact? Answer with exactly YES or NO."""

        response = generate(
            system_instruction="You are a precise evaluation judge. Answer only YES or NO.",
            user_prompt=prompt,
            model=JUDGE_MODEL,
            temperature=0.0,
        )
        if response.strip().upper().startswith("YES"):
            recalled += 1

    return recalled / len(facts)


def tone_accuracy(generated_email: str, target_tone: str) -> float:
    """Hybrid: Python heuristics (30%) + LLM judge tone classification (70%)."""
    heuristic_score = _tone_heuristic(generated_email, target_tone)
    llm_score = _tone_llm_judge(generated_email, target_tone)
    return round(0.3 * heuristic_score + 0.7 * llm_score, 4)


def _tone_heuristic(email: str, target_tone: str) -> float:
    """Rule-based tone scoring using linguistic markers."""
    email_lower = email.lower()
    score = 0.5

    formal_markers = [
        r"\bdear\b", r"\bsincerely\b", r"\bbest regards\b", r"\bi am writing\b",
        r"\bkindly\b", r"\brespectfully\b", r"\bhereby\b", r"\bfurthermore\b",
    ]
    casual_markers = [
        r"\bhey\b", r"\bhi\b", r"\bthanks\b", r"\bcheers\b", r"\bawesome\b",
        r"\bcool\b", r"\bbtw\b", r"!", r"\bguys\b", r"\bfolks\b",
    ]
    urgent_markers = [
        r"\burgent\b", r"\bimmediately\b", r"\basap\b", r"\bcritical\b",
        r"\baction required\b", r"\bescalat", r"\bimmediate\b",
    ]
    empathetic_markers = [
        r"\bunderstand\b", r"\bapologize\b", r"\bsorry\b", r"\bappreciate\b",
        r"\bpatience\b", r"\bthank you for\b", r"\bvalue\b", r"\bwarmly\b",
    ]

    marker_map = {
        "formal": formal_markers,
        "casual": casual_markers,
        "urgent": urgent_markers,
        "empathetic": empathetic_markers,
    }

    target = target_tone.lower()
    if target not in marker_map:
        return 0.5

    target_matches = sum(1 for m in marker_map[target] if re.search(m, email_lower))
    target_total = len(marker_map[target])

    if target_total > 0:
        score = min(1.0, target_matches / (target_total * 0.3))

    return round(score, 4)


def _tone_llm_judge(email: str, target_tone: str) -> float:
    """Ask the LLM to classify the tone, then check against target."""
    prompt = f"""Classify the tone of this email as exactly one of: formal, casual, urgent, empathetic.

EMAIL:
{email}

Answer with exactly one word: formal, casual, urgent, or empathetic."""

    response = generate(
        system_instruction="You are a precise tone classifier. Answer with exactly one word.",
        user_prompt=prompt,
        model=JUDGE_MODEL,
        temperature=0.0,
    )
    detected = response.strip().lower().rstrip(".")
    return 1.0 if detected == target_tone.lower() else 0.0


FILLER_PHRASES = [
    r"i wanted to reach out",
    r"i hope this email finds you well",
    r"as per our previous conversation",
    r"please do not hesitate to",
    r"at the end of the day",
    r"going forward",
    r"in this regard",
    r"with all due respect",
    r"it goes without saying",
    r"needless to say",
    r"as a matter of fact",
    r"in order to",
]


def conciseness_score(generated_email: str, reference_email: str) -> float:
    """Pure Python: word-count ratio + filler-phrase penalty."""
    gen_words = len(generated_email.split())
    ref_words = len(reference_email.split())

    if ref_words == 0:
        return 0.0

    ratio_penalty = abs(gen_words - ref_words) / ref_words
    length_score = max(0.0, 1.0 - ratio_penalty)

    if gen_words > 2 * ref_words:
        length_score = 0.0

    email_lower = generated_email.lower()
    filler_count = sum(1 for p in FILLER_PHRASES if re.search(p, email_lower))
    filler_penalty = filler_count * 0.05

    return round(max(0.0, length_score - filler_penalty), 4)
