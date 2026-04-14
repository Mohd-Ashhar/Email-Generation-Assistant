from evaluation.scenarios import SCENARIOS
from evaluation.evaluator import evaluate_all

MODEL_A = "gpt-4o-mini"
MODEL_B = "gpt-4o"


def run_comparison(approach: str = "few_shot") -> tuple[list[dict], list[dict]]:
    print(f"=== Running Model A: {MODEL_A} ({approach}) ===")
    results_a = evaluate_all(SCENARIOS, approach=approach, model=MODEL_A)

    print(f"\n=== Running Model B: {MODEL_B} ({approach}) ===")
    results_b = evaluate_all(SCENARIOS, approach=approach, model=MODEL_B)

    return results_a, results_b
