"""Use a public rule trace to decide whether to show a synthetic exhibit label."""
import json
from pathlib import Path

from rule_validation import evaluate_path, read_json

FIXTURE = Path(__file__).with_name("fixtures") / "exhibit.json"
REQUIRED = ("record-item", "verify-credit")


def preview_label(document):
    """Ask for positive support at both steps, even if the path completes."""
    result = evaluate_path(document)
    if tuple(step["id"] for step in document["steps"]) != REQUIRED:
        raise ValueError("expected record-item followed by verify-credit")

    trace = result["trace"]
    # A successful step can preserve someone else's earlier support.
    missing = [row["id"] for row in trace
               if row["candidate_result"]["evaluation_result"] != "TRIGGER"]
    return {
        "outcome": result["outcome"],
        "final_candidate": result["final_candidate_state"],
        "unconfirmed_steps": missing,
        "unvisited_steps": result["unvisited_step_ids"],
        "show_preview": result["outcome"] == "COMPLETE" and not missing,
    }


def examples():
    """Vary one field per case, starting each time from the same two steps."""
    document = read_json(FIXTURE)
    item, credit = document["steps"]
    for name, first, second in (
        ("both-confirmed", item, credit),
        ("credit-absent", item, dict(credit, source="ABSENT")),
        ("item-absent", dict(item, source="ABSENT"), credit),
        ("credit-pending", item, dict(credit, condition="MISSING")),
        ("item-disputed", dict(item, condition="CONFLICT"), credit),
    ):
        yield {"case": name, **preview_label(dict(document, steps=[first, second]))}


if __name__ == "__main__":
    print(json.dumps(list(examples()), indent=2))
