# Pang · Pangram 4.1 false-positive study

**No passage in this archive met all the study criteria.** Pangram marked an 825-word passage of literary criticism as 84.3% AI-generated. The essay appeared in 2026, over four years after the publication cutoff. A comparison passage from a 2010 dissertation on the same novelist came back 100% human.

[Study log](gradient/RESULTS.md) · [Repetition test](repetition/results.md) · [Evidence guide](research/README.md) · [Chart and data](chart/README.md)

## What would have counted?

The [December 2026 research brief](research/handoff.md#what-counts-as-a-win) asked whether Pangram 4.1 would flag a passage known to predate 2022. A qualifying example needed all four conditions.

- At least **750 consecutive words** from a single human-authored work.
- Evidence that the exact wording, including the translation or edition, was published by **31 December 2021**.
- A gzip-compressed size of at least **25%** of the original UTF-8 byte length.
- At least **75%** combined AI-generated and AI-assisted coverage across the entire document on version 4.1.

## What the evidence shows

| Evidence | Result | What limits the conclusion |
| --- | --- | --- |
| [Archived reports](research/notes/per_document_score_datasets.md) | Of 277 responses, 196 identified version 4.1. Of those, 92 met the coverage threshold and 27 also met the word count. | The researchers dated 17 of the 27 to after 2021. The other 10 lacked a confirmed publication date. |
| [Repetition test](repetition/results.md) | Both the whale-poem excerpt and Gertrude Stein’s complete *Portrait of Constance Fletcher* received 100% human scores. | The whale poem was a control. Its compressed size was only 4.4% of the original. |
| [Poetry sweep](gradient/RESULTS.md#poetry-sweep) | The study log records **234 scans and zero flags**. | The [candidate list](gradient/poetry/cands.json) contains 396 entries and the [queue](gradient/poetry/queue.json) has 236. The archive does not establish which two queued entries account for the difference. |
| [Comparison data](gradient/public_null/) | All 1,000 abstract records and 138 separate sections of *Moby-Dick* carry a Human label. | These are archived results. Individual passages can fall below the study’s minimum length. |

The study deliberately selected unusual passages. Some appear in multiple records. Adding these counts together would overstate the sample, and the results cannot establish a general false-positive rate.

## Check the archive

Run these commands from the repository root with Python 3. They use the standard library, read local files and require no account or API credits.

```sh
python3 tools/verify.py
python3 gradient/pub_hist.py
```

The [verifier](tools/verify.py) checks stored hashes, counts, labels and chart inputs. The [histogram script](gradient/pub_hist.py) summarizes window scores from the subset of archived reports that identify version 4.1. Neither command reruns Pangram. The [evidence guide](research/README.md) explains what can be rebuilt from the stored inputs.

## Reading the chart

The chart plots **363 recorded scores** in scan order. Each point represents the highest AI likelihood among windows of at least 40 words in a scan. The highest plotted score was roughly **10⁻⁹** at position 65. The chart places the 82 recorded zeros in a separate band.

![Archived scan scores in three groups, with the highest point near ten to the minus ninth and exact zeros along the bottom](chart/pangram_scans_light_v2.png)

Window likelihood and document coverage answer different questions. The red line illustrates a window threshold. The 75% eligibility rule applies to the whole document. The later 2026 essay result is outside this chart. See the [chart notes](chart/README.md) for the encoding, scale and limits.

**Private research archive · 1–2 December 2026.** The files include third-party texts and account-specific report references. Keep the repository private. Historical notes reflect what was known at the time.
