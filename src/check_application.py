"""Local, deterministic reference checker; does not independently verify assertions."""
import json
import sys
from pathlib import Path

MAXIMUM = {"duties": 40, "tools": 25, "seniority": 20, "communication": 15}
OUTPUTS = {"assessment", "amendments", "google_docs", "files"}
CHECKS = {"identity", "font", "header_links", "hierarchy", "spacing", "page_count", "visual_review", "data_privacy"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def decide(data):
    require(isinstance(data, dict), "input must be an object")
    candidate = data.get("active_candidate")
    require(isinstance(candidate, str) and bool(candidate.strip()), "active candidate required")
    require(candidate == data.get("profile_candidate"), "candidate mismatch")
    output = data.get("output")
    require(isinstance(output, str) and output in OUTPUTS, "explicit output choice required")
    gates = data.get("hard_gates")
    require(isinstance(gates, dict) and bool(gates), "explicit hard gates required")
    require(all(isinstance(v, str) and v in {"pass", "fail", "unknown"} for v in gates.values()), "invalid hard gate")
    scores = data.get("scores")
    require(isinstance(scores, dict) and set(scores) == set(MAXIMUM), "all score categories required")
    require(all(type(scores[k]) is int and 0 <= scores[k] <= limit for k, limit in MAXIMUM.items()), "score outside bounds")
    evidence = data.get("evidence")
    require(isinstance(evidence, list) and bool(evidence), "evidence map required")
    for row in evidence:
        require(isinstance(row, dict) and row.get("candidate") == candidate, "evidence candidate mismatch")
        require(isinstance(row.get("requirement"), str) and bool(row["requirement"].strip()), "requirement required")
        require(type(row.get("essential")) is bool, "essential must be boolean")
        require(isinstance(row.get("status"), str) and row["status"] in {"direct", "transferable", "unknown", "gap"}, "invalid evidence status")
    final = data.get("final_checks", {})
    require(isinstance(final, dict) and set(final) <= CHECKS, "invalid final checks")
    require(all(v is None or type(v) is bool for v in final.values()), "final checks must be true, false or null")
    score = sum(scores.values())
    failed_gates = [k for k, v in gates.items() if v == "fail"]
    unknown_gates = [k for k, v in gates.items() if v == "unknown"]
    missing = [r["requirement"] for r in evidence if r["essential"] and r["status"] in {"unknown", "transferable"}]
    gaps = [r["requirement"] for r in evidence if r["essential"] and r["status"] == "gap"]
    if failed_gates or gaps or score < 50:
        verdict = "NAY"
    elif unknown_gates or missing or score < 70:
        verdict = "CONDITIONAL YAY"
    else:
        verdict = "YAY"
    draft_allowed = output != "assessment" and verdict != "NAY" and not unknown_gates and not missing
    outstanding = sorted(k for k in CHECKS if final.get(k) is not True) if output in {"google_docs", "files"} else []
    release = draft_allowed and output in {"google_docs", "files"} and not outstanding
    return {"verdict": verdict, "fit_score": score, "failed_gates": failed_gates,
            "unknown_gates": unknown_gates, "essential_evidence_to_confirm": missing,
            "essential_gaps": gaps, "draft_allowed": draft_allowed,
            "document_checks_outstanding": outstanding, "document_assertions_complete": release,
            "human_review_required": True}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 1, "usage: check_application.py INPUT.json")
        result = decide(json.loads(Path(argv[0]).read_text(encoding="utf-8")))
    except (ValueError, OSError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
