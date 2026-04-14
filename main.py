import argparse
import sys

from src.generator import generate_email
from evaluation.scenarios import SCENARIOS
from evaluation.evaluator import evaluate_all
from evaluation.report import generate_report
from comparison.runner import run_comparison
from comparison.analysis import compare


def cmd_generate(args):
    email = generate_email(
        intent=args.intent,
        facts=args.facts,
        tone=args.tone,
        approach=args.approach,
        model=args.model,
    )
    print(email)


def cmd_evaluate(args):
    print(f"Running evaluation with {args.model} ({args.approach})...\n")
    results = evaluate_all(SCENARIOS, approach=args.approach, model=args.model)
    generate_report(results, output_dir="output")


def cmd_compare(args):
    print("Running model comparison...\n")
    results_a, results_b = run_comparison(approach=args.approach)
    generate_report(results_a, output_dir="output")
    compare(results_a, results_b, output_dir="output")


def main():
    parser = argparse.ArgumentParser(
        description="Email Generation Assistant — Generate, evaluate, and compare professional emails."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    gen_parser = subparsers.add_parser("generate", help="Generate a single email")
    gen_parser.add_argument("--intent", required=True, help="Email purpose")
    gen_parser.add_argument("--facts", nargs="+", required=True, help="Key facts to include")
    gen_parser.add_argument("--tone", required=True, choices=["formal", "casual", "urgent", "empathetic"])
    gen_parser.add_argument("--approach", default="few_shot", choices=["few_shot", "zero_shot"])
    gen_parser.add_argument("--model", default="gpt-4o-mini")
    gen_parser.set_defaults(func=cmd_generate)

    eval_parser = subparsers.add_parser("evaluate", help="Run evaluation on 10 scenarios")
    eval_parser.add_argument("--approach", default="few_shot", choices=["few_shot", "zero_shot"])
    eval_parser.add_argument("--model", default="gpt-4o-mini")
    eval_parser.set_defaults(func=cmd_evaluate)

    cmp_parser = subparsers.add_parser("compare", help="Compare two models on all scenarios")
    cmp_parser.add_argument("--approach", default="few_shot", choices=["few_shot", "zero_shot"])
    cmp_parser.set_defaults(func=cmd_compare)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
