"""Summarize local Pangram 4.1 window scores by document and window label."""

import json
import math
from collections import Counter, defaultdict
from pathlib import Path


REPORTS = Path(__file__).resolve().parents[1] / "research" / "snapshots"
EDGES = [-99, -30, -20, -15, -12, -10, -8, -6, -4, -3, -2, -1, -0.3, 0.01]


def document_group(payload):
    if payload["fraction_human"] >= 0.999:
        return "Human ≥99.9%"
    if payload["fraction_ai"] + payload["fraction_ai_assisted"] >= 0.75:
        return "AI + assisted ≥75%"
    return "Other"


def log_score(value):
    # Preserve the original histogram's sentinel for an exact zero.
    return -99 if value == 0 else math.log10(value)


def main():
    counts = Counter()
    groups = defaultdict(list)
    for path in sorted(REPORTS.glob("*.json")):
        payload = json.loads(path.read_text(encoding="utf-8")).get("response_payload") or {}
        if str(payload.get("version")) != "4.1":
            continue
        group = document_group(payload)
        counts[group] += 1
        for window in payload.get("windows") or []:
            value = window.get("ai_likelihood")
            if value is not None:
                groups[group, window["label"]].append(log_score(value))

    if not counts:
        raise SystemExit(f"No version 4.1 reports found in {REPORTS}")
    print(f"{sum(counts.values())} archived Pangram 4.1 documents")
    for group, n in sorted(counts.items()):
        print(f"  {n:3}  {group}")
    print("\nAll scored windows, log10 scale (-99 represents zero)")
    print("Histogram edges", EDGES)
    print(f"{'Document group':<20} {'Window label':<15} {'N':>5}  {'P10':>6} {'P50':>6} {'P90':>6} {'Max':>6}  Histogram")
    for (group, label), values in sorted(groups.items()):
        values.sort()
        bins = [sum(lo <= x < hi for x in values) for lo, hi in zip(EDGES, EDGES[1:])]
        # Use the same lower order statistic as the original exploratory script.
        q = [values[int(p * (len(values) - 1))] for p in (0.1, 0.5, 0.9, 1)]
        print(f"{group:<20} {label:<15} {len(values):5}  " +
              " ".join(f"{n:6.2f}" for n in q) + f"  {bins}")


if __name__ == "__main__":
    main()
