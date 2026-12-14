"""Report archived square-root results or recompute from audited local ballots."""
import argparse
from pathlib import Path
import runpy

import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recompute", action="store_true",
                        help="Run all 101 rules on local recovered_ballots/")
    args = parser.parse_args()
    if args.recompute:
        runpy.run_path("governance_frontier.py", run_name="__main__")
        folder = Path("governance_frontier")
    else:
        folder = Path("archive")
    rows = pd.read_csv(folder / "square_root.csv")
    print(rows[["title", "validated", "linear_winner", "winner", "runner_up",
                "runner_up_k"]].to_string(index=False))
    print(f"Recovered {rows.raw_records.sum():,} records, "
          f"{rows.positive_power_records.sum():,} with positive power.")
    for label, sample in [("All", rows), ("Validated", rows[rows.validated])]:
        print(f"{label}: {sample.outcome_changed.sum()}/{len(sample)} winners changed.")
    if not rows.validated.all():
        print("Results marked validated=False are provisional.")


if __name__ == "__main__":
    main()
