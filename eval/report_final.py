"""Replay the frozen Alphabet check and count each verdict. No live calls or file writes."""
from pathlib import Path
import json
from score import score_round


def main():
    run = score_round("final", live=False)
    summary = run["summary"]
    recorded = json.loads(Path(__file__).with_name("results_roundfinal.json").read_text())["summary"]
    if run["unused_replies"] or summary["failed_calls"]:
        raise SystemExit("Replay incomplete. Check the recordings.")
    # The recorded engine predates the off-page box fix in 3d13967.
    if recorded["engine_sha256"] != "c927e4961c75f9e5cdc80d507c87330e525af16a5e9ea52b7f8fbb584ecfb036":
        raise SystemExit("Unexpected reference engine. Check the saved report.")
    if summary["engine_sha256"] != "6093583cb0eb837bd0435552344c8fdbb6a7afacffd6cb278dbfd42a6368d5ce":
        raise SystemExit("Engine changed. Run this report at its published revision.")
    fields = ["true_exact", "true_numbers", "old_false_by_class", "new_false_by_class"]
    print("Cases | Count | Matched | Called wrong | Refused")
    true = summary["true_exact"]
    print("Reported", summary["true_numbers"], true["match"], true["wrong"], true["refused"], sep=" | ")
    totals = [0, 0, 0, 0]
    for label, prefix in [("Original changes", "false_"), ("Additional changes", "new_false_")]:
        names = [prefix + key for key in ("numbers", "passed", "called_wrong", "refused")]
        fields.extend(names)
        values = [summary[key] for key in names]
        if sum(values[1:]) != values[0]:
            raise SystemExit("Verdicts do not account for all changes.")
        print(label, *values, sep=" | ")
        totals = [a+b for a, b in zip(totals, values)]
    print("All changes", *totals, sep=" | ")
    changed = [field for field in fields if summary[field] != recorded[field]]
    if changed:
        raise SystemExit("Differs from the frozen result in " + ", ".join(changed))
    print("The counts match the saved result across both sets of changes.")


if __name__ == "__main__":
    main()
