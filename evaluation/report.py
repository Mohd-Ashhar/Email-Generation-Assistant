import json
import os
import pandas as pd


METRIC_DEFINITIONS = {
    "fact_recall": {
        "name": "Fact Recall",
        "range": "0.0–1.0",
        "description": "Proportion of input key facts semantically present in the generated email.",
        "method": "LLM-as-a-Judge (GPT-4o-mini) checks each fact individually. Score = recalled_facts / total_facts.",
    },
    "tone_accuracy": {
        "name": "Tone Accuracy",
        "range": "0.0–1.0",
        "description": "How well the generated email matches the requested tone.",
        "method": "Hybrid: 30% Python heuristic (linguistic tone markers) + 70% LLM judge (tone classification). Final = 0.3 * heuristic + 0.7 * llm_judge.",
    },
    "conciseness": {
        "name": "Conciseness",
        "range": "0.0–1.0",
        "description": "Whether the email length is appropriate compared to the human reference.",
        "method": "Pure Python: 1.0 - |gen_words - ref_words| / ref_words, with filler-phrase penalty (0.05 per filler). Emails exceeding 2x reference length score 0.",
    },
}


def generate_report(results: list[dict], output_dir: str = "output") -> None:
    os.makedirs(output_dir, exist_ok=True)

    df = pd.DataFrame(results)
    csv_cols = ["scenario_id", "intent", "tone", "approach", "model", "fact_recall", "tone_accuracy", "conciseness", "overall"]
    df[csv_cols].to_csv(os.path.join(output_dir, "evaluation_report.csv"), index=False)

    averages = {
        "fact_recall": round(df["fact_recall"].mean(), 4),
        "tone_accuracy": round(df["tone_accuracy"].mean(), 4),
        "conciseness": round(df["conciseness"].mean(), 4),
        "overall": round(df["overall"].mean(), 4),
    }

    json_report = {
        "metric_definitions": METRIC_DEFINITIONS,
        "results": results,
        "averages": averages,
    }

    with open(os.path.join(output_dir, "evaluation_report.json"), "w") as f:
        json.dump(json_report, f, indent=2)

    print(f"\nReports saved to {output_dir}/")
    print(f"  Average Fact Recall:    {averages['fact_recall']}")
    print(f"  Average Tone Accuracy:  {averages['tone_accuracy']}")
    print(f"  Average Conciseness:    {averages['conciseness']}")
    print(f"  Overall Average:        {averages['overall']}")
