# Hidden-score survey — 2 December 2026

Every Pangram report carries a per-window `ai_likelihood` (read from the report JSON at
`https://web.pangram.com/api/history/<uuid>/`). A flag needs roughly 0.5; the figures below are log10 of the
highest score in any window of 40+ words. "0" means the score underflowed to exactly zero.

## Baselines (no credits)
- 58 earlier account scans (handoff): best -18.2 (child-friendly CRC), median -27.9, 13 exactly 0.
- 1,000 public 2020-21 abstracts on 4.1: best -18.5, 99th percentile -20.0.
- Passages older models flagged (WildAI rows, bridal hair): -41.8, -29.0, -36.6, -27.1 — lower than Turing or Aquinas.

## Probes scanned on Pangram 4.1 (all headline 100% human)
| Probe (about 300 words) | Dated source | log10 score |
|---|---|---|
| Investopedia, compound interest | Wayback 2019 | -41.4 |
| Indeed, cover letter guide | Wayback 2019 | 0 |
| Healthline, benefits of exercise | Wayback 2019 | 0 |
| HubSpot, digital marketing | Wayback 2019 | 0 |
| wikiHow, write an essay | Wayback 2019 | 0 |
| Byju's, photosynthesis | Wayback 2019 | 0 |
| IBM, machine learning explainer | Wayback 2020 | -28.4 |
| AWS, what is cloud computing | Wayback 2019 | 0 |
| SparkNotes, Gatsby themes | Wayback 2019 | 0 |
| Toppr, essay on pollution | Wayback 2019 | 0 |
| UKEssays, management essay | Wayback 2020 | -24.1 |
| Forbes Coaches Council post | Wayback 2020 | -23.5 |
| Roget's Thesaurus entries | 1911 | -18.7 |
| Capablanca chess game score | 1921 | -21.0 |
| Beeton knitting pattern | 1870 | -34.2 |
| Ulysses, Penelope (unpunctuated) | 1922 | 0 |
| Gadsby (lipogram) | 1939 | -22.7 |
| CIA World Factbook data listing | 1990 | 0 |
| Time Cube | Wayback 2010 | -39.3 |
| KJV 1 Chronicles genealogy | 1611 | 0 |
| KJV Numbers 7 | 1611 | 0 |
| Stein, Constance Fletcher opening | 1922 | 0 |
| Street Fighter V Ryu move data (SuperCombo wiki rev. 194327) | 20 Aug 2021 | 0 |
| Whale poem opening, 754 words | 2006 | 0 |
| Stein, Constance Fletcher complete, 3,110 words | 1922 | -19.1 |

Stop rule (nothing above -12) triggered. Credits: 2,153 at the start of the day's experiments, 2,029 at the end.
Probe texts and hashes: survey/probes.json, survey2/probes2.json, sfv/probe_sfv.txt.

## Later the same day

### More targeted probes (all headline 100% human)
| Probe | log10 score |
|---|---|
| Universal Declaration, human translations (repo snapshot 27 Dec 2021): Hawaiian, Maori, Yoruba, Tok Pisin, Navajo, Latin | 0 each |
| Universal Declaration, Greenlandic | -33.7 |
| "English As She Is Spoke" (1855), anecdotes | -25.8 |

### Poetry sweep
- Source: Poetry Foundation corpus (Hugging Face `suayptalha/Poetry-Foundation-Poems`), the 396 poems of 760+ words,
  ordered from most to least repetitive by gzip ratio. Queue and hashes: poetry/queue.json; selection rule: poetry/select.py.
- Each excerpt: the poem's opening lines up to the first line boundary at or past 760 words, scanned alone on Pangram 4.1.
- Scanned: 234 poems. Flagged: 0. Every result in account history from today is labelled Human.
- Hidden scores for the first 27: best -18, eleven exactly 0 — the same range as every other class.
- Plan page (read only): free trial of Pangram Individual, 3,000 credits, refill in 7 days, next invoice $20.
- Balance at the end of the day: 102.

## Bernhard essay (Di Massa, "A Resolute Thomas Bernhard", JCLA 49.1, Spring 2026) — NOT eligible: published 2026
Source of the earlier 10^-9 outlier (account scan 14fa955f-6307-4f77-bcb4-cd22089d078c, 2,462 words from the middle of the essay).
| Slice | Words (Pangram) | Result on 4.1 | Report |
|---|---|---|---|
| "Their story is the chronicle of a downfall" … "the totality of human perception." | 767 | 96.2% human, 3.8% AI-assisted | 76825d9e-122e-4c5c-a20e-d9a351f14f8a |
| "The initial Promethean gesture" … "pure and senseless sound." | 770 | 100% human | 3edfb920-dad1-4edd-9a8d-a6ce59a88d23 |
| Section 3: "This conceptual framework proves" … "may take distance from them." | 825 | AI Detected: 84.3% AI-generated, 0% assisted, 15.7% human | e3a940ce-95df-4458-8b6a-4c4c514e9e2c |
Section 3 was entered with PDF line breaks unwrapped, "self-destructive" re-hyphenated and one footnote digit removed.
The first four paragraphs scored 1.0 in every segment; the fifth ("More precisely, following in Kafka's wake…") scored exactly 0.
Balance after these scans: 77.

## Pre-2022 Bernhard criticism (comparison for the 2026 essay)
Paul J. Buchholz, "Monologue Overgrown: Revising the World with Speech in Franz Kafka, Robert Walser and Thomas Bernhard", Cornell PhD dissertation, August 2010 (eCommons bitstream 4fa6200a-9a40-431e-91e8-68c8caab9920). Chapter 3, one paragraph: "In other words, to look for the “engagement” of Bernhard’s works" … "unpublished predecessor to Frost."
- 824 whitespace words (Pangram: 850), gzip 0.454, SHA-256 9f5d49888f20c1da39a7312747ec784586d7f4bb16e601510d2e1adfe80709b3; two footnote digits removed; uploaded as RTF, stored text hash matches.
- Pangram 4.1: 100% human, one segment, hidden score about 10^-44. Report 3d4475c9-f329-4ec4-bdfd-62c56dbd00e8. Balance after: 68.
