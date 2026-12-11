"""Check the frozen study evidence offline. No files are modified."""

import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def check(description, actual, expected):
    if actual != expected:
        raise SystemExit(f"FAIL  {description} (expected {expected}, found {actual})")


def verify_texts():
    manifest = read_json("repetition/manifest.json")
    check("manifest size", len(manifest), 6)
    expected = {entry["file"]: entry["sha256"] for entry in manifest}
    log = (ROOT / "repetition/results.md").read_text(encoding="utf-8")
    hashes = re.findall(r"SHA-256 ([0-9a-f]{64})", log)
    check("separate follow-up hash count", len(hashes), 1)
    expected["7_stein_constance_fletcher_complete.txt"] = hashes[0]
    check("repetition inputs", sorted(p.name for p in (ROOT / "repetition").glob("*.txt")),
          sorted(expected))
    for name, digest in expected.items():
        check(name, hashlib.sha256((ROOT / "repetition" / name).read_bytes()).hexdigest(), digest)

    count = 0
    for name, field, key, size in [
        ("survey/probes.json", "text", "sha256", 29),
        ("survey2/probes2.json", "text", "sha256", 13),
        ("udhr/udhr_probes.json", "probe", "probe_sha", 67),
    ]:
        rows = read_json("gradient/" + name)
        check(name, len(rows), size)
        for i, row in enumerate(rows, 1):
            digest = hashlib.sha256(row[field].encode("utf-8")).hexdigest()
            check(f"{name} row {i}", digest, row[key])
        count += len(rows)
    print(f"OK  {len(expected)} repetition inputs and {count} prepared passages match their SHA-256 hashes")


def verify_reports():
    files = sorted((ROOT / "research/snapshots").glob("*.json"))
    reports = [read_json(path).get("response_payload") or {} for path in files]
    v41 = [r for r in reports if str(r.get("version")) == "4.1"]
    covered = [r for r in v41 if r["fraction_ai"] + r["fraction_ai_assisted"] >= 0.75]
    long_enough = [r for r in covered if r["word_count"] >= 750]
    check("snapshot counts", (len(reports), len(v41), len(covered), len(long_enough)),
          (277, 196, 92, 27))
    print("OK  277 snapshots, 196 on 4.1, 92 meet coverage, 27 also meet length")
    # Dating and authorship require a separate review of the source material.


def verify_comparisons():
    folder = ROOT / "gradient/public_null"
    for year in (2020, 2021):
        path = folder / f"sample_{year}.replay.jsonl"
        lines = path.read_text(encoding="utf-8").splitlines()
        check(path.name, len(lines), 500)
        for i, line in enumerate(lines, 1):
            r = json.loads(line)["response"]
            check(f"{path.name} row {i}", (str(r["version"]), r["prediction_short"]),
                  ("4.1", "Human"))
    with (folder / "summary.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    check("Moby-Dick records", len(rows), 138)
    for row in rows:
        check(row["section_id"], (row["pangram_version"], row["prediction"]), ("4.1", "Human"))
    print("OK  1,000 abstract records and 138 Moby-Dick sections labeled Human on 4.1")


def verify_poetry_and_chart():
    candidates = read_json("gradient/poetry/cands.json")
    order = read_json("gradient/poetry/order.json")
    queue = read_json("gradient/poetry/queue.json")
    check("candidate and queue counts", (len(candidates), len(queue)), (396, 236))
    # Compare whole records without dumping their contents on failure.
    check("candidate order", order == sorted(candidates, key=lambda row: row["gzip"]), True)
    check("queue prefix", queue == order[:len(queue)], True)
    print("OK  396 candidates, 236 queued (the study log separately reports 234 scans)")

    text = (ROOT / "chart/scores_encoded.txt").read_text(encoding="ascii").strip()
    check("score encoding", bool(re.fullmatch(r"(?:[a-j]{2}|zz){363}", text)), True)
    digits = str.maketrans("abcdefghij", "0123456789")
    pairs = [text[i:i + 2] for i in range(0, len(text), 2)]
    peak = min((int(pair.translate(digits)), i)
               for i, pair in enumerate(pairs, 1) if pair != "zz")
    check("chart zeros and peak", (pairs.count("zz"), peak), (82, (9, 65)))
    print("OK  363 chart positions, 82 zeros, peak 10^-9 at position 65")


if __name__ == "__main__":
    verify_texts()
    verify_reports()
    verify_comparisons()
    verify_poetry_and_chart()
