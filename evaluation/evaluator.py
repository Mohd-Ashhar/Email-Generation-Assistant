from src.generator import generate_email
from evaluation.metrics import fact_recall, tone_accuracy, conciseness_score


def evaluate_scenario(
    scenario: dict,
    approach: str = "few_shot",
    model: str = "gpt-4o-mini",
) -> dict:
    print(f"  Scenario {scenario['id']}: Generating email...")
    generated = generate_email(
        intent=scenario["intent"],
        facts=scenario["facts"],
        tone=scenario["tone"],
        approach=approach,
        model=model,
    )

    print(f"  Scenario {scenario['id']}: Evaluating fact recall...")
    fr = fact_recall(generated, scenario["facts"])

    print(f"  Scenario {scenario['id']}: Evaluating tone accuracy...")
    ta = tone_accuracy(generated, scenario["tone"])

    print(f"  Scenario {scenario['id']}: Evaluating conciseness...")
    cs = conciseness_score(generated, scenario["reference_email"])

    overall = round((fr + ta + cs) / 3, 4)

    return {
        "scenario_id": scenario["id"],
        "intent": scenario["intent"],
        "tone": scenario["tone"],
        "approach": approach,
        "model": model,
        "generated_email": generated,
        "fact_recall": fr,
        "tone_accuracy": ta,
        "conciseness": cs,
        "overall": overall,
    }


def evaluate_all(
    scenarios: list[dict],
    approach: str = "few_shot",
    model: str = "gpt-4o-mini",
) -> list[dict]:
    results = []
    for scenario in scenarios:
        result = evaluate_scenario(scenario, approach, model)
        print(f"  Scenario {scenario['id']}: Done — Overall: {result['overall']}")
        results.append(result)
    return results
