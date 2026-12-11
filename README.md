# Pang

Pang contains source texts, saved reports, and Python scripts for studying false positives in Pangram 4.1, an AI writing detector. The study looked for human writing published before 2022 that Pangram classified as mostly AI-generated or AI-assisted.

## Quick start

Cloning requires access to the private repository. Both analysis scripts run offline with Python 3 and the standard library. They read the archived data without changing it or submitting new scans.

```sh
git clone https://github.com/otaliptus/pang.git
cd pang
python3 tools/verify.py
python3 gradient/pub_hist.py
```

- [`verify.py`](tools/verify.py) checks file hashes, record counts, prediction labels, and chart data. A successful run prints five `OK` lines. A failed check exits with a nonzero status.
- [`pub_hist.py`](gradient/pub_hist.py) prints a histogram of scores for each combination of document classification and text segment label. Its first line should read `196 archived Pangram 4.1 documents`.

## Results

**No passage met all the [study criteria](research/handoff.md#what-counts-as-a-win).** Of 196 reports from Pangram 4.1, 92 marked at least 75% of the text as AI-generated or AI-assisted. Only 27 of those covered at least 750 words.

The [source review](research/notes/per_document_score_datasets.md#5-is-there-a-public-feed-of-shared-pangram-reports-that-can-be-searched-for-old-human-text-flagged-on-41) found evidence that 17 of the 27 texts were written after 2021. The remaining 10 had no verifiable publication date.

A separate [poetry experiment](gradient/RESULTS.md#poetry-sweep) recorded 234 scans, all labeled human. The study deliberately selected unusual and repetitive writing, so these results cannot establish Pangram’s overall false-positive rate.

## Repository layout

| Path | Contents |
| --- | --- |
| [`research/`](research/) | Study criteria, source notes, and [277 saved responses](research/snapshots/) across multiple detector versions |
| [`gradient/`](gradient/) | Text samples, preparation scripts, score analysis, and [experiment results](gradient/RESULTS.md) |
| [`repetition/`](repetition/) | Test passages, checksums, and [results for repetitive writing](repetition/results.md) |
| [`chart/`](chart/) | Encoded scores, plotting scripts, and [exported figures](chart/README.md#figure-variants) |
| [`tools/`](tools/) | Offline data verification |

See the [reproduction guide](research/README.md#rebuild-selected-outputs) to rebuild selected datasets and charts from saved inputs. Some generators overwrite tracked files.
