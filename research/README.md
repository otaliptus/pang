# Evidence guide

[Study overview](../README.md) · [December 2 results](../gradient/RESULTS.md) · [Chart notes](../chart/README.md)

## Read the study in order

1. The [handoff](handoff.md) records the historical criteria, the first 58 reports, leads and local comparisons. Its opening instructions belong to the original research session. The Turkish poetry CSV mentioned there was absent from the source folder.
2. The [strategy report](strategy.md) explains why the search focused on dated passages. The [background notes](notes/) cover [bounty history](notes/bounty_state_and_public_attempts.md), [reported flags](notes/documented_flags_and_text_classes.md), [model behavior](notes/pangram_internals_and_error_data.md) and [per-document evidence](notes/per_document_score_datasets.md). Section 5 of that last note records publication checks for the 27 reports that met the length and coverage cutoffs.
3. The [repetition experiment](../repetition/results.md) records two scans. Input 1 triggered the stopping rule, so inputs 2–6 were skipped. Input 7 was a separate follow-up. The [manifest](../repetition/manifest.json) covers the first six files. The results log supplies the seventh hash.
4. The [survey log](../gradient/RESULTS.md) records the wider search, the poetry sweep and the comparison between two essays. In that log, a negative number is a base-10 logarithm. A literal zero marks a reported score of zero.

## Where the records live

| Directory | Contents |
| --- | --- |
| [snapshots/](snapshots/) | 277 saved JSON responses. Of these, 256 have a model version and 21 lack a usable report payload. The archive includes multiple model versions. |
| [gradient/public_null/](../gradient/public_null/) | Two files of 500 abstract results each. The CSV covers a separate set of 138 sections of *Moby-Dick*. |
| [gradient/survey/](../gradient/survey/) and [survey2/](../gradient/survey2/) | Archived sources and 42 prepared excerpts. Some are shorter than the minimum qualifying length. |
| [gradient/udhr/](../gradient/udhr/) | XML sources and 67 prepared translation excerpts. Prepared files alone do not prove a submission. |
| [gradient/poetry/](../gradient/poetry/) | Source CSV, candidate list, sorted order and queue. Candidate records contain source offsets and hashes. |
| [gradient/sfv/](../gradient/sfv/), [mtlike/](../gradient/mtlike/) and [bernhard/](../gradient/bernhard/) | Further comparisons using game data, translated prose and literary criticism. |
| [chart/](../chart/) | Encoded chart values, six figure variants and their generators. |

## Rebuild selected outputs

Use a disposable clone for these commands. Each generator reads and writes files relative to its working directory. Running it can overwrite a saved result. The Python scripts below work offline and use the standard library.

| From the repository root | Output |
| --- | --- |
| `(cd gradient/survey && python3 extract.py)` | Extracts the saved webpages into `probes.json`. |
| `(cd gradient/udhr && python3 prep.py)` | Prepares up to 300 words per language in `udhr_probes.json`. |
| `(cd gradient/poetry && python3 select.py)` | Rebuilds `cands.json`. The saved order and queue are separate files. |
| `(cd chart && python3 make_chart_light2.py)` | Regenerates the featured SVG and HTML. The PNG is a separate export. |

The original brief names Python 3.15 for gzip measurement. Compression defaults and library versions can change the stored ratios. Compare text hashes first. The six survey pages with embedded scripts removed from the Git copy retain the paragraphs used by the extractor. The separate `gradient/survey/fetch.py` script contacts external archives and is unnecessary for offline verification.

The archive contains selected reports and manual notes. It cannot reproduce the hosted detector, check account balances or establish publication dates automatically.
