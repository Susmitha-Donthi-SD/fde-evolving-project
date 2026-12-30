"""Offline eval runner (Sprint 4, increment 4.2). Grow golden_set.jsonl to 40 cases.

Usage (from repo root):  uv run --project backend python evals/run_evals.py
Exits non-zero if accuracy falls below the threshold, so CI can block the PR (4.6).
"""

import argparse
import json
import sys
from pathlib import Path

from sdc.agent.graph import run_until_approval
from sdc.domain import TradeBreak

GOLDEN = Path(__file__).with_name("golden_set.jsonl")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-accuracy", type=float, default=0.8)
    args = parser.parse_args()

    cases = [json.loads(line) for line in GOLDEN.read_text().splitlines() if line.strip()]
    correct = 0
    for case in cases:
        tb = TradeBreak(
            break_id=case["id"],
            trade_id="TRD-EVAL",
            counterparty_id="CP-EVAL",
            description=case["description"],
        )
        state = run_until_approval(tb)
        got = state.triage.break_type.value if state.triage else None
        ok = got == case["expected_break_type"]
        correct += ok
        print(f"{'PASS' if ok else 'FAIL'} {case['id']}: expected={case['expected_break_type']} got={got}")

    accuracy = correct / len(cases) if cases else 0.0
    print(f"\nbreak-type accuracy: {accuracy:.0%} ({correct}/{len(cases)})")
    # TODO: RAG faithfulness / context precision, trajectory eval, LLM-as-judge on drafts.
    return 0 if accuracy >= args.min_accuracy else 1


if __name__ == "__main__":
    sys.exit(main())
