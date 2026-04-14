import json
import os


def compute_averages(results: list[dict]) -> dict:
    metrics = ["fact_recall", "tone_accuracy", "conciseness", "overall"]
    return {m: round(sum(r[m] for r in results) / len(results), 4) for m in metrics}


def find_biggest_failure(results_a: list[dict], results_b: list[dict]) -> dict:
    """Find the scenario+metric where the lower-performing model had the biggest gap."""
    metrics = ["fact_recall", "tone_accuracy", "conciseness"]
    avg_a = compute_averages(results_a)
    avg_b = compute_averages(results_b)

    worse_results = results_b if avg_b["overall"] < avg_a["overall"] else results_a
    better_results = results_a if avg_b["overall"] < avg_a["overall"] else results_b

    worst_gap = 0.0
    worst_info = {}

    for i in range(len(worse_results)):
        for metric in metrics:
            gap = better_results[i][metric] - worse_results[i][metric]
            if gap > worst_gap:
                worst_gap = gap
                worst_info = {
                    "scenario_id": worse_results[i]["scenario_id"],
                    "intent": worse_results[i]["intent"],
                    "metric": metric,
                    "worse_score": worse_results[i][metric],
                    "better_score": better_results[i][metric],
                    "gap": round(gap, 4),
                }

    return worst_info


def compare(results_a: list[dict], results_b: list[dict], output_dir: str = "output") -> dict:
    os.makedirs(output_dir, exist_ok=True)

    avg_a = compute_averages(results_a)
    avg_b = compute_averages(results_b)

    model_a = results_a[0]["model"]
    model_b = results_b[0]["model"]

    winner = model_a if avg_a["overall"] >= avg_b["overall"] else model_b
    loser = model_b if winner == model_a else model_a

    failure = find_biggest_failure(results_a, results_b)

    report = {
        "model_a": {
            "name": model_a,
            "averages": avg_a,
            "results": results_a,
        },
        "model_b": {
            "name": model_b,
            "averages": avg_b,
            "results": results_b,
        },
        "winner": winner,
        "biggest_failure": {
            "model": loser,
            "details": failure,
        },
        "recommendation": (
            f"{winner} is recommended for production. "
            f"It achieved an overall average of {max(avg_a['overall'], avg_b['overall'])} "
            f"vs {min(avg_a['overall'], avg_b['overall'])} for {loser}."
        ),
    }

    with open(os.path.join(output_dir, "comparison_report.json"), "w") as f:
        json.dump(report, f, indent=2)

    print(f"\n=== Comparison Results ===")
    print(f"  {model_a}: Overall {avg_a['overall']} (FR: {avg_a['fact_recall']}, TA: {avg_a['tone_accuracy']}, CS: {avg_a['conciseness']})")
    print(f"  {model_b}: Overall {avg_b['overall']} (FR: {avg_b['fact_recall']}, TA: {avg_b['tone_accuracy']}, CS: {avg_b['conciseness']})")
    print(f"  Winner: {winner}")
    if failure:
        print(f"  Biggest failure: {loser} on scenario {failure.get('scenario_id')} ({failure.get('metric')}) — gap of {failure.get('gap')}")
    print(f"\nComparison report saved to {output_dir}/comparison_report.json")

    return report
