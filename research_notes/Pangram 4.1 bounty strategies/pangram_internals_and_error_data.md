# Pangram 4.1 internals and published error data

Scope note. Read-only web research on 2 December 2026. Nothing was submitted to any detector and no login was used. Source marks: **(opened)** = I read the page text myself; **(secondhand)** = search-engine summary only, page not opened. Version marks: **[4.1]**, **[4.0]**, **[3.x]**, **[pre-3]** say which model a statement was made about. Items already in the handoff file (aggregate 70/781,981 and 33/1,000,000 counts, the "2 of 20,100" UW figure, IETF email, pangrambot dataset, sentientsystems ablation, NIST, Fusion 360, alphaXiv, WildAI) are not repeated except where a new detail changes their meaning.

How the Pangram 4 technical report was read: the text came from the alphaXiv markdown mirror, and the nine passages relied on below were then confirmed present in the official PDF with `pdftotext`.

---

## 1. Architecture, training data, hard-negative mining, mirror prompts, and how false positives are driven down

### Takeaway
Pangram 4.x is a fine-tuned causal mixture-of-experts LLM with token-level heads and a CRF decoder, trained on pre-2022 human text paired with same-topic "synthetic mirror" AI text, then retrained after mining human texts the candidate model wrongly flags. Low false positives come from five stacked mechanisms: broad pre-2022 data, hard-negative mining over internet-scale corpora, heavier loss on human errors, threshold calibration on millions of documents, and a release gate of "embarrassing failure" unit tests on famous texts.

### Cited Findings

**Model and architecture**
- **[4.1]** The 4.1 card says "Model training: No change from Pangram 4" and "Model inference: No change from Pangram 4"; everything architectural below is therefore 4.0 documentation that 4.1 inherits by reference. (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)
- **[4.0]** Backbone is "a causal, open-weight sparse mixture-of-experts language model" with four linear heads: a 15-class segment-level head (overall AI involvement in a window), a 3-class tokenwise provenance head (Human / AI-Assisted / AI-Generated per token), a binary mixed-authorship head, and a 4-class humanizer head trained as a stop-gradient probe. (opened) — [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4)
- **[4.0]** Trained in two LoRA stages; tokenwise training uses "Repeat2" (each 512-token window is repeated twice and the loss applied to the second copy so every token sees the whole window). Trained 4 days on 8 H100 GPUs. (opened) — [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4)
- **[4.0]** Pangram 4 has "6x as many parameters as Pangram 3.3" and is the first mixture-of-experts Pangram model. (opened) — [Pangram 4 technical blog post](https://www.pangram.com/blog/pangram-4-technical)

**Training data**
- **[4.0]** Human training text by category (approximate): creative writing 22.2%, scientific and medical 18.0%, reference and educational 15.9%, consumer reviews 10.6%, social/Q&A/chat 10.4%, general web and mixed 8.2%, news 6.6%, essays and academic writing 4.9%, professional and finance 3.1%. (opened) — [Pangram 4 Technical Report, Figure 2, via alphaXiv text](https://www.alphaxiv.org/abs/2607.pangram-4.md); [official PDF](https://pangram-public.s3.us-east-1.amazonaws.com/pdf/pangram_4_technical_report.pdf)
- **[4.0]** Training data is "either openly licensed for commercial use or their rights are owned by the company"; not trained on user submissions, API customer data, or "unauthorized Internet crawls". Human corpora are described as "similar to corpora used to train large language models". (opened) — [Pangram 4 Technical Report §2.1](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[4.0]** AI side generated in-house with "75 of the most popular models". (opened) — [Pangram 4 technical blog post](https://www.pangram.com/blog/pangram-4-technical)
- **[4.0]** Pangram still relies on a pre-2022 human training set: "It is not presently known how long a pre-2022 training set will continue to be sufficient". (opened) — [Pangram 4 technical blog post](https://www.pangram.com/blog/pangram-4-technical)

**Synthetic mirrors**
- **[4.0]** Two-step mirror prompt: (1) "What is the topic of this article? ⟨Original Document⟩" → topic X; (2) "Write an article about X". Mirrors are "often grounded by additional metadata", e.g. titles or keywords; for Q&A data the question alone can be the prompt. Purpose: "topic invariance", so the model learns "How was this text written?" not "What is this text about?". Mirrors that repeat "a significant portion of the original document" verbatim are discarded. (opened) — [Pangram 4 Technical Report §2.2](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[general, Oct 2026]** CEO Max Spero's example: a 500-word 10th-grade essay on Moby-Dick is paired with an AI-written 500-word essay on Moby-Dick "in the style of a 10th grader". (opened) — [Big Think interview, 21 Oct 2026](https://bigthink.com/?p=597786)
- **[pre-3]** The original paper names the algorithm "hard negative mining with synthetic mirrors" and says it gives "orders of magnitude lower false positive rates on high-data domains such as reviews". (opened, abstract only) — [arXiv 2402.14873](https://arxiv.org/abs/2402.14873)

**Hard-negative mining / active learning**
- **[4.0]** "After training the Pangram 4 model candidate, we do a round of offline active learning... running inference on a large pool of reserved data to find hard negatives: human text that the current checkpoint labels as AI. These samples are incorporated into our data pipeline, synthetically mirrored, and added to the training dataset. Pangram 4 is then retrained from scratch on the resulting combined dataset." (opened) — [Pangram 4 Technical Report §4.2](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[pre-4, Sep 2025]** Pangram calls this "the main reason we are able to drive our false positive rate down to near-zero"; hard negatives are found by "large-scale search over Internet-scale datasets like the ones used to train LLMs". Hard negatives are described as cases "where a human just decides to write in a very similar fashion to an AI language model... by coincidence". (opened) — [All About False Positives in AI Detectors](https://www.pangram.com/blog/all-about-false-positives-in-ai-detectors)
- **[general]** The initial model is trained on about 1 million documents; mining and retraining is repeated for "several cycles". (opened) — [How AI Detection Works](https://www.pangram.com/research/how-it-works)
- **[general, Oct 2026]** Spero: the roughly 99%-accurate base model is used "to search a larger corpus of text examples, find the ones it still fails on or is unsure about, and then bring those back into the training set by creating synthetic mirrors for each". (opened) — [Big Think interview](https://bigthink.com/?p=597786)

**Other false-positive controls**
- **[pre-4, Sep 2025]** Loss weighting: "When the model gets a human document wrong, it is 'penalized' by a much heavier factor than if it gets an AI document wrong." Calibration: threshold chosen on "millions of documents". (opened) — [All About False Positives](https://www.pangram.com/blog/all-about-false-positives-in-ai-detectors)
- **[pre-4, Sep 2025]** Release gate: three tiers of false-positive tests (holdout sets of roughly 10,000 to 10,000,000 pre-ChatGPT documents; hand-checked "VIP" sets of about 1,000; "challenge sets" of 10–100 that include "previously reported false positives" plus recipes, poetry and movie scripts) and unit tests: "Our current unit test suite requires us to predict human for documents like the Declaration of Independence, famous lines from literature, and our own website copy and blog posts. If any single one of these unit tests fails, we block deployment". (opened) — [All About False Positives](https://www.pangram.com/blog/all-about-false-positives-in-ai-detectors)
- **[4.0]** The humanizer head is kept as a stop-gradient probe because, in ablations, letting its gradients into the backbone "kept top-level FPR equivalent, but concentrated the failures in specific registers: academic writing and ESL essays". (opened) — [Pangram 4 Technical Report §4.1](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[4.0]** Pre-launch red-teaming: a GPT-5.6 Sol Codex agent had API access for 24 hours to find false-positive gaps. "The false positive search covered a wide variety of historical and contemporary literature, official and legal records, patents and filings, public minutes, engineering and incident records, medical reports, field notes, learner writing, and interviews. Zero new false positives were found". Separately, employees and early testers stress-tested for a week and feedback was used "to refine our calibration and postprocessing procedure". (opened) — [Pangram 4 Technical Report §5.9.2](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[general]** User false-positive reports "are used for manual human review and diagnostics only — we never benchmark or train on user data". (opened) — [Is Pangram accurate?, 16 Oct 2026](https://www.pangram.com/blog/is-pangram-accurate)
- **[general]** Law-firm marketing page: "Pangram is tuned to reduce false positives caused by boilerplate clauses, statutory language, and citation-heavy sections" and "uses 'Hard Negative Mining' to ensure human-written legalese isn't falsely flagged". Marketing copy, no data. (opened) — [Pangram for law firms](https://www.pangram.com/use-cases/law-firms)

**EditLens (basis of the AI-Assisted label)**
- **[3.x/4.x]** EditLens trains a regression model on similarity metrics between a human original and its AI-edited version to predict "the amount of AI editing present". AI-assisted training examples in Pangram 4 are made "by applying AI edits to human-written documents", with tokenwise labels assigned by lexical and semantic alignment. (opened, abstract; opened) — [arXiv 2510.03154](https://arxiv.org/abs/2510.03154); [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4)

### Inferences
- The mining loop searches the same kind of open, pre-2022, internet-scale corpora that a bounty hunter can search. A text that sits in FineWeb, Common Crawl-style dumps, Wikipedia, Project Gutenberg-style book sets or common review/news datasets has probably either been trained on as "human" or been run through the miner. This fits the handoff's 58 clean scans, which were drawn mostly from well-known, widely mirrored sources.
- The surviving false positives should therefore be text that (a) is absent from open licensed corpora (undigitized, paywalled, PDF-only, niche-language) and (b) happens to sit near the human/AI boundary. Condition (a) alone is not enough: an independent test on 2.9 million words of never-digitized books found nothing (see section 5).
- The ablation names academic writing and ESL essays as the registers where false positives concentrated in a design Pangram tested and rejected (humanizer gradients flowing into the backbone). It is not a description of the shipped model, and 4.1 scored 0 of 15,420 on ESL essays. It is weak, indirect evidence of where the backbone's margin is thinnest; the 4.0 domain table, where academic writing is the highest mainstream prose domain, is the stronger evidence.
- The human training mix is thin on essays/academic (4.9%) and professional/finance (3.1%) relative to creative writing (22.2%). Thin coverage plus formal register is a plausible reason academic and professional prose carries more residual risk than fiction.
- Famous canonical texts are a poor bet: they are explicit deployment-blocking unit tests.

### Gaps
- The backbone model is not named (only "a popular open-weight MoE model", per a critic's quotation of the report).
- No public list of the mined hard negatives, the reserve pool, or the datasets inside each training category.
- I did not open the full text of arXiv 2402.14873 or 2510.03154, only their abstracts; details beyond the abstracts are not asserted here.
- Whether 4.1 involved any retraining is not stated. The card says "no change" to training and inference yet reports changed error rates, a new output field and finer resolution (see section 3).

---

## 2. Per-domain and per-language false-positive tables; which are highest

### Takeaway
The 4.1 card publishes a per-language table but no per-domain table. Highest 4.1 language: Portuguese 0.0157%, then Czech, Hindi, Hungarian and Ukrainian at 0.0090%. The only per-domain table for the 4 series is 4.0 data (reused unchanged in a 4.1-era blog post): Poetry 0.078%, Recipes 0.049%, Academic Writing 0.019%, AWS Documentation 0.017%, How-To Articles 0.016%.

### Cited Findings

**[4.1] By language (FineWeb2, pre-2022 subsets)** (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)

| Rate | Languages |
|---|---|
| 0.0157% | Portuguese |
| 0.0090% | Czech, Hindi, Hungarian, Ukrainian |
| 0.0052% | French, German, Korean, Russian |
| 0.0026% | Arabic, Italian, Polish, Spanish, Turkish, Vietnamese |
| 0.0000% | Chinese, Dutch, Greek, Japanese, Persian, Romanian, Swedish, Urdu |

- **[4.1]** The English set is "FineWeb English, in-scope": Pangram "decided to further clean this data, finding and excluding junk text such as spam, advertising and programmatically generated documents" and "preprocessed the documents, removing a selection of non-textual features". It calls the result "a more challenging dataset" and says "for Pangram 4.1 we return to our standard of calibrating our headline false positive rate to roughly 1 in 10,000". (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)
- **[4.1]** Evaluation rule: "we use the prediction_short field" and "report any Mixed prediction as a misclassification". (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)
- **[4.1-era post, model version of this table not stated]** By length: 50–99 words FPR 0.02% (FNR 1.29%); 100–249 words 0.009% (0.41%); 250–499 words 0.004% (0.21%). No bucket above 499 words is published. The same post reuses 4.0 domain data, so this table may be 4.0 or 4.1. (opened) — [Is Pangram accurate?](https://www.pangram.com/blog/is-pangram-accurate)
- **[4.1]** Third-party sets on the card: Liang et al. non-native English, N 91, FPR 0.000%; Jabarian and Imas "standard, full length", N 15,936, FPR 0.000%. (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)
- **[4.1]** Zero false positives on 15,420 essays by students with English as an additional language (9 datasets, 16 countries, 51 first-language groups). (opened) — [How accurate is Pangram AI detection on ESL?](https://www.pangram.com/blog/how-accurate-is-pangram-ai-detection-on-esl)

**[4.0] By domain** (opened) — [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4)

| Dataset | FPR | N |
|---|---|---|
| Poetry | 0.078% | 12,769 |
| Recipes | 0.049% | 22,421 |
| Academic Writing (English) | 0.019% | 62,971 |
| AWS Documentation | 0.017% | 11,652 |
| How-To Articles, Multilingual | 0.016% | 166,194 |
| Movie Scripts | 0.010% | 9,989 |
| News (Multilingual) | 0.003% | 100,199 |
| Biomedical Research Papers | 0.002% | 65,053 |
| Amazon Reviews (Multilingual) | 0.000% | 10,425 |
| Creative Writing, long-form, English | 0.000% | 10,495 |
| Speeches | 0.000% | 1,058 |

- **[4.0 data shown in a 4.1 post]** The 16 Oct 2026 "Is Pangram accurate?" post headlines 4.1 but its domain table is identical, row for row, to the 4.0 card and its prose says "Pangram 4's performance". It adds: "Poetry had the highest false-positive rate among domains — poems are harder to classify because they tend to be short and highly formatted." (opened) — [Is Pangram accurate?](https://www.pangram.com/blog/is-pangram-accurate)
- **[4.0] By language:** Ukrainian 0.0361%; Portuguese 0.0078%; Russian 0.0052%; Dutch, French, German, Spanish, Vietnamese 0.0026%; all other supported languages 0.0000%. Overall: English 41 / 1,000,000 = 0.0041%; multilingual 14 / 996,273 = 0.0014%. (opened) — [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4)
- **[4.0]** Non-native English: 1 false positive in 24,586 (ELLIPSE 0/3,899; ICNALE 0/5,593; PELIC 1/15,005; Liang TOEFL 0/89). (opened) — [Pangram 4 Technical Report, Table 9](https://www.alphaxiv.org/abs/2607.pangram-4.md)

**[3.3] By domain** (opened) — [Pangram 3.3 model card](https://www.pangram.com/research/model-card/pangram-3-3)
- Poetry 0.49% (12,769); Academic Writing, Google Translated 0.17% (600); How-To 0.04%; News 0.03%; Academic Writing 0.02%; Recipes 0.02%; Amazon Reviews, Creative Writing, Biomedical, AWS Documentation 0.01%; Speeches, Movie Scripts 0.00%.
- **[3.3.2]** On the same 1,000,000 FineWeb texts used for 4.0, Pangram 3.3.2's FPR was 0.0539%. (opened) — [Pangram 4 Technical Report §5.3](https://www.alphaxiv.org/abs/2607.pangram-4.md)

**[version unclear, pre-4.0] Older, wider domain table** (opened) — [All About False Positives, dated 15 Sep 2025](https://www.pangram.com/blog/all-about-false-positives-in-ai-detectors)
- Recipes 0.23%; Wikipedia (Arabic) 0.08%; Wikipedia (Spanish) 0.07%; How-To Articles 0.07%; Poems 0.05%; Wikipedia (Japanese) 0.02%; Wikipedia (English) 0.016%; Product Reviews (Japanese) 0.015%; Social Media Q&A 0.01%; Creative Writing, Short Stories 0.009%; Product Reviews (Spanish) 0.008%; Academic Essays 0.004%; Product Reviews (English) 0.004%; Books 0.003%; Scientific Abstracts 0.001%; News 0.001%; US Business Reviews 0.0004%; Code Documentation, Congressional Transcripts, Medical Papers, Hollywood Movie Scripts, Political Speeches 0.0%.
- The same post explains the pattern: Pangram does best when "the text is long", "written in complete sentences", "the domain is well-represented in common online training sets" and "the text contains more creative input, and is less formulaic"; "domains such as recipes and poetry are the weakest, because the text tends to be short, not written in complete sentences... and are generally rarer online".

### Inferences
- **A vendor "false positive" is a much lower bar than the bounty.** `prediction_short` is Human only when at least 90% of characters are human (section 4), so a document with 11% flagged counts among the 70. The bounty needs 75% flagged. 70 in 781,981 is an upper bound on bounty-grade hits in clean English web prose, and the true share is unknown.
- **Implied counts (my back-calculation, not published).** The language rates are consistent with two sample sizes: about 38,400 documents for most languages (0.0026% ≈ 1 document) and about 11,100 for Czech, Hindi, Hungarian and Ukrainian (0.0090% ≈ 1 document; on 4.0, Ukrainian's 0.0361% ≈ 4 documents, which makes the 4.0 language counts sum exactly to the published 14). On that reading, 4.1 has about 6 Portuguese false positives, 2 each in French, German, Korean and Russian, and 1 each in ten other languages: about 24 of the 33, leaving about 9 across 81 unsupported languages. Portuguese is the only supported language with more than two, and it doubled from about 3 on 4.0.
- **The language ranking is weak evidence.** Four of the five "highest" languages are single documents in small samples. Only Portuguese (about 6) is a repeated signal, and the handoff already records eight clean Portuguese scans.
- **Implied 4.0 domain counts (back-calculation):** How-To ≈ 27, Academic ≈ 12, Recipes ≈ 11, Poetry ≈ 10, News ≈ 3, AWS docs ≈ 2, Movie scripts 1, Biomedical ≈ 1. By count, how-to articles and academic writing produce the most flagged documents; by rate, poetry and recipes.
- **Bounty-compatible domains.** Poetry and recipes have the highest rates but poems rarely reach 750 words with gzip ≥ 0.25, and recipes and how-to lists risk the "unnaturally formulaic" exclusion. Academic writing (0.019% on 4.0, the top mainstream prose domain) and long how-to/instructional prose written in full sentences are the published high-rate domains that can plausibly satisfy the length and gzip rules.
- **Length works against the bounty.** FPR falls by 5x from 50–99 words to 250–499 words. Nothing is published above 499 words, but the trend implies a lower rate again at 750+.
- **Speculative:** Pangram dropped 218,019 of 1,000,000 FineWeb documents (spam, ads, programmatic text), stripped "non-textual features" from the rest, and called the result "more challenging". Either change could be the cause. One possible reading is that junk pages and page furniture were easy human calls, so clean prose draws relatively more flags; the card does not say.

### Gaps
- No per-domain FPR table for 4.1. No per-language N on either card. No FPR for documents of 500+ or 750+ words.
- No published distribution of how much of each false-positive document was flagged (10% versus 100%), and no list of the 70 or 33 documents.
- The Sep 2025 blog table carries no model version; it predates 3.0 by date but the page links to the Pangram 4 technical post, so it may have been partly updated.
- Whether the 4.1 FineWeb2 set is the same documents as the 4.0 set is unclear (N changed from 996,273 to 1,000,000, and the card says the multilingual headline set was also changed).

---

## 3. What changed from 4.0 to 4.1, and from 3.x to 4.0

### Takeaway
Pangram published only two 4.1 changes: verdict flips under small edits fell from 1.08% to 0.15%, and the dashboard now signals less certainty under 150 words. No changelog names any domain fix. On the unchanged AI test sets 4.1's false-negative rates rose (English 0.3396% → 0.3652%, multilingual 1.24% → 1.99%), and its headline false-positive target was reset to about 1 in 10,000, so 4.1 is not simply a stricter 4.0; the pattern fits a recalibration plus finer segmentation, not a retrain. The false-positive figures themselves are not like-for-like because both human evaluation sets were changed.

### Cited Findings

**4.0 → 4.1**
- **[4.1]** Released 19 October 2026 "with improvements to overall accuracy and performance under uncertainty". (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)
- **[4.1]** "Changes from Pangram 4": "Predictions are more stable under small edits. Across 29,103 paired edits, the incidence of unintended verdict flips decreases from 1.08% in Pangram 4 to 0.15% in Pangram 4.1" and "Dashboard UI has changed to reflect less certainty for text under 150 words." These are the only two listed. (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)
- **[4.1]** New output `class_probabilities` (posterior for Human, AI-Assisted, AI-Generated per segment). "Model resolution: Slightly improved from Pangram 4. You may occasionally see shorter segments". Inputs, document-level outputs, training and inference: "No change from Pangram 4". (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)
- **[4.1 vs 4.0]** Headline numbers side by side (opened) — [4.1 card](https://www.pangram.com/research/model-card/pangram-4-1); [4.0 card](https://www.pangram.com/research/model-card/pangram-4):

| Metric | 4.0 | 4.1 |
|---|---|---|
| English FPR | 41 / 1,000,000 = 0.0041% (uncleaned FineWeb) | 70 / 781,981 = 0.0090% (cleaned FineWeb) |
| Multilingual FPR | 14 / 996,273 = 0.0014% | 33 / 1,000,000 = 0.0033% |
| English FNR | 1,766 / 519,993 = 0.3396% | 1,899 / 520,000 = 0.3652% |
| Multilingual FNR | 1.24% | 1.99% (3,793 / 190,149) |

- **[4.1 vs 4.0]** Language shifts: Ukrainian 0.0361% → 0.0090%; Portuguese 0.0078% → 0.0157%; Czech, Hindi, Hungarian 0.0000% → 0.0090%; Korean 0.0000% → 0.0052%; French and German 0.0026% → 0.0052%; Dutch 0.0026% → 0.0000%. (opened) — same two cards.
- **[4.1 vs 4.0]** Out-of-scope lists differ. 4.0 lists "Short conversational replies, answers to questions with a single factual answer, source code, tables of contents, reference sections, templated or automated writing, instructions and technical manuals, and text dominated by mathematical notation". 4.1 lists "code, markup, or Markdown text; tables of contents and reference sections; templated or automated writing; AI translations, such as from Google Translate; instructions, recipes and technical manuals; text dominated by mathematical notation; and figure text like axis labels or tabular data". New in 4.1: Markdown/markup, AI translations, recipes, figure text. Dropped in 4.1: short conversational replies, single-factual-answer text, and the advice to strip headers and footers. (opened) — same two cards.
- **[4.x]** Calibration parameters "are fitted on held-out calibration data and may vary between model releases"; the minimum segment length "is a configurable postprocessing choice rather than a fixed property of the model". (opened) — [Pangram 4 Technical Report §4.3.3](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[4.0]** Pangram itself listed context instability as an open problem at 4.0 launch: "Occasionally, a subset of a longer text will receive different predictions depending on whether it is isolated or embedded in the surrounding document... we hope to be able to minimize this effect with better calibration." (opened) — [Pangram 4 technical blog post](https://www.pangram.com/blog/pangram-4-technical)
- **[API]** The API selector `pangram-4` serves whichever minor version is current: "a request using `pangram-4` can return version `4.0` or `4.1`"; the response `version` field identifies it. (opened) — [Pangram API docs, Models](https://docs.pangram.com/api-reference/models)
- No 4.1 announcement post exists: the site map lists `introducing-pangram-4`, `pangram-4-technical` and `pangram-4-migration-guide` but nothing for 4.1, and the Product Updates listing shows none. (opened) — [pangram.com sitemap](https://www.pangram.com/sitemap.xml); [Product Updates](https://www.pangram.com/blog?category=productUpdates)

**3.x → 4.0**
- **[4.0]** Released 29 July 2026. "Changes from Pangram 3.3": "Replaces previous algorithm for boundary detection with a tokenwise model and document-level structured decoder"; "Substantially improves heterogeneous-mixed text recall"; "Adds humanizer detection". (opened) — [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4)
- **[4.0 vs 3.3.2]** FPR on the same 1M FineWeb set: 0.0539% → 0.0041% ("14x fewer false positives"). AI-polished text called AI: 0.18% → 0.01%. Pangram 4 "outperforms Pangram 3.3.2 at every length bucket" for both error types (figure only, no numbers). (opened) — [Pangram 4 Technical Report §5.3–5.5](https://www.alphaxiv.org/abs/2607.pangram-4.md); [Pangram 4 technical blog post](https://www.pangram.com/blog/pangram-4-technical)
- **[4.0 vs 3.x]** Calibration moved from per-segment to global: "In Pangram 3, we calibrated individual segments and subsequently aggregated them with adaptive boundaries. Consequently, the effect of aggregation on the false positive and false negative tradeoff was difficult to control." (opened) — [Pangram 4 Technical Report §4.3.1](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[4.0 vs 3.x]** Labels collapsed: "Lightly AI-Assisted" and "Moderately AI-Assisted" became "AI-Assisted". Billing moved from per 1,000 words to per 100 words. Pangram 3.3.2 stayed the API default until 30 September 2026. (opened) — [Pangram 4 Migration Guide](https://www.pangram.com/blog/pangram-4-migration-guide)
- **[3.3]** In 3.3 the label came from thresholds on one score: ≤0.25 Human, 0.25–0.5 Lightly AI-assisted, 0.5–0.75 Moderately AI-assisted, ≥0.75 AI. 3.3.1 (15 May 2026) changed only the long-document segmentation algorithm and affected only documents over 450 words. 3.3 "reduced false positive rate on non-native English writing". (opened) — [Pangram 3.3 model card](https://www.pangram.com/research/model-card/pangram-3-3)
- **[domain shifts 3.3 → 4.0]** Poetry 0.49% → 0.078%; News 0.03% → 0.003%; How-To 0.04% → 0.016%; but Recipes 0.02% → 0.049%, AWS Documentation 0.01% → 0.017%, Movie Scripts 0.00% → 0.010%. (opened) — [3.3 card](https://www.pangram.com/research/model-card/pangram-3-3); [4.0 card](https://www.pangram.com/research/model-card/pangram-4)

### Inferences
- **Why 4.0 flags vanished on 4.1.** No changelog names a fix for short text, technical writing or any domain. The best-supported explanation is the 7x drop in edit-induced verdict flips: 4.0 flags that sat near the decision boundary (the kind that flip when a title is added or a line is changed) are the ones 4.1 removes. The handoff's 3.3.2 bridal-hair flag that disappeared when its title was restored is the same pattern one generation earlier.
- **4.1 looks like recalibration and postprocessing, not a new model.** Training and inference are "no change", while calibration and minimum segment length are documented as tunable per release, and the card's wording is "performance under uncertainty".
- **The like-for-like evidence is the false-negative rise.** The AI test sets are the same size and description on both cards (520,000 English, 190,149 multilingual) and 4.1 misses more on both. Because a Mixed verdict counts as an error in both directions, a model that emits more partial, small-segment labels ("shorter segments") would raise FNR and FPR together. If that is what happened, 4.1's human-text errors lean toward small partial flags, and a wholesale 75%+ flag on human text is rarer than the document-level rate suggests. This is a reading of the numbers, not something Pangram states.
- **The multilingual false-positive rise (14 → 33) is suggestive only.** Both rows are labelled "FineWeb2, all 104 evaluated languages", but the 4.1 card says the multilingual headline set was also changed, N differs (996,273 vs 1,000,000), and the calibration target was loosened to about 1 in 10,000. The rise may come from the new set, the new target, or the model.
- **The English 0.0041% and 0.0090% are not comparable** (different documents, different calibration target), so they do not show whether 4.1 is looser or tighter on English prose.
- The 4.0 → 4.1 additions to the out-of-scope list (recipes, Markdown, figure text, AI translations) read as an admission of where 4.0/4.1 errors were being reported.

### Gaps
- No statement of what was technically changed between 4.0 and 4.1 (new calibration data, new CRF parameters, new minimum run length, or a retrain).
- No 4.0 result on the cleaned 781,981-document set, so no like-for-like English comparison.
- The 4.0 card prints "23,578" false negatives beside a 1.24% multilingual FNR on 190,149 samples; 23,578 / 190,149 is 12.4%, so one of the two figures on the card is a typo.
- No per-domain 4.1 numbers, so it is unknown whether recipes, poetry or academic writing moved.

---

## 4. How "AI-generated coverage" and "AI-assisted coverage" are computed

### Takeaway
Coverage is the character-weighted share of the document whose sentences end up labelled AI-Generated or AI-Assisted after overlapping 512-token windows (stride 256) are averaged, decoded by a smoothing CRF, voted per sentence and merged into runs of at least about two sentences. The bounty's test is `fraction_ai + fraction_ai_assisted ≥ 0.75`, a far higher bar than the vendor's own false-positive definition (`fraction_human < 0.90`).

### Cited Findings

**Pipeline** (all **[4.0]**, inherited by **[4.1]** through "Model inference: No change from Pangram 4")
- Windows: "we divide the document into overlapping windows of at most 512 source tokens with a stride of 256; the final window is anchored to the end of the document". Each window is run with Repeat2. (opened) — [Pangram 4 Technical Report §4.3.2](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- Each window yields three signals: a 15-bucket estimate of the AI fraction of the window, 3-way logits for every token, and a mixed-authorship probability. "Raw token and segment logits are averaged across all windows containing token i". (opened) — [Technical Report §4.3.2–4.3.3](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- The 15-bucket window score is projected onto the three classes: human weight max(0, 1−2f), assisted weight peaking at f = 0.5, AI weight max(0, 2f−1). (opened) — [Technical Report §4.3.3](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- Decoding: a calibrated three-state linear-chain CRF with a Potts penalty for changing label between adjacent tokens, min(0, −λ + γ·m), where m is the mixed-authorship evidence at that boundary; "λ ≥ 0 is the smoothness penalty, and γ controls how strongly mixed evidence can relax that penalty". Viterbi gives the labels; forward-backward gives token probabilities. The humanizer head "does not contribute". (opened) — [Technical Report §4.3.3](https://www.alphaxiv.org/abs/2607.pangram-4.md); [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4)
- Sentence voting: "Product output is constrained to sentence-level resolution. Sentences end at terminal punctuation (including a trailing quote or bracket), a blank line, or the end of the document. Tokens are assigned to sentences by character midpoint. Every token in a sentence is replaced by the sentence's majority Viterbi label. Deterministic tie-breaking is used to make the operation fully reproducible." (opened) — [Technical Report §4.3.3](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- Minimum segment: runs shorter than L_min are merged into a neighbour (same-label neighbours win; otherwise the longer neighbour). The card says the minimum is "currently tuned to around 2 sentences". (opened) — [Technical Report §4.3.3](https://www.alphaxiv.org/abs/2607.pangram-4.md); [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4)
- Document fractions: "The character-weighted fraction of the analyzed document assigned to each provenance class. These values are between 0.0 and 1.0 and sum to 1.0." Formula: characters assigned to class c divided by characters in the document. (opened) — [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4); [Technical Report §4.3.4](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- Headline label `prediction_short`: Human when ≥ 90% of characters are human; AI when ≥ 80% are AI-generated; otherwise Mixed. (opened) — [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4)
- Segment fields: `ai_assistance_score` = P(AI-Generated) + 0.5 × P(AI-Assisted), "not the probability of the displayed discrete label"; `confidence` (High/Medium/Low) is the mean CRF marginal of the displayed class and "is not a calibrated probability estimate". (opened) — [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4)
- Label meanings: Human includes text where AI contribution is negligible, "e.g., light copyediting, literal translation, spelling and grammar fixes"; AI-Assisted means "co-authored and homogeneously mixed"; AI-Generated means solely or mostly AI-authored. (opened) — [Technical Report §3.3](https://www.alphaxiv.org/abs/2607.pangram-4.md)

**Length limits**
- **[4.1]** "at least 50 words, written primarily in complete sentences". Dashboard maximum 18,725 words per scan; file uploads up to 30 MB (help page last reviewed 24 Jul 2026, before Pangram 4's release, so the live limit may differ). (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1); [Minimum and maximum input sizes](https://www.pangram.com/knowledge-hub/minimum-and-maximum-input-sizes)

**Preprocessing and input format**
- **[4.x]** "Pangram removes adversarial Unicode characters and normalizes mixed-script homoglyph attacks before tokenization. File inputs are converted to text before inference." API: "Pangram 4 may normalize the submitted text before inference; window offsets refer to this returned value." (opened) — [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4); [API docs, AI Detection](https://docs.pangram.com/api-reference/ai-detection)
- **[4.1]** "Raw text and .docx files are recommended over PDFs when available, as PDF parsing can occasionally introduce unintended artifacts." (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)
- **[4.0]** "For best results, human-written headers, footers, instructions, and other extraneous formatting should be removed before checking a document." This sentence is absent from the 4.1 card but repeated in the 4.1-era accuracy post. (opened) — [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4); [Is Pangram accurate?](https://www.pangram.com/blog/is-pangram-accurate)

**Dashboard, API, extension**
- API returns `fraction_ai`, `fraction_ai_assisted`, `fraction_human`, segment counts, `version`, and a `windows` array with per-segment label, score, confidence, character offsets, word and token counts; `public_dashboard_link: true` returns a shareable dashboard page for the same result. (opened) — [API docs, AI Detection](https://docs.pangram.com/api-reference/ai-detection)
- The extension's text scanner works on a selection of at least 50 words and offers "View full analysis" and "Share result". Shared links show "the scan overview and segment details" to people without an account. (opened) — [Scanning text with the Chrome extension](https://www.pangram.com/knowledge-hub/scanning-text-with-the-chrome-extension); [How to share a result](https://www.pangram.com/knowledge-hub/how-to-share-an-ai-detection-result)
- A single model version is deployed across products: the 3.3.1 note says it "replaces Pangram 3.3 in all of our products". (opened) — [Pangram 3.3 model card](https://www.pangram.com/research/model-card/pangram-3-3)
- Conflict in Pangram's own docs: the API reference still glosses windows as "overlapping segments (windows) that are each classified independently", while the 4.0 card says output is "a complete, non-overlapping sequence of variable-length segments". The card and technical report are the detailed and newer description. (opened) — [API docs](https://docs.pangram.com/api-reference/ai-detection); [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4)
- Conflict on the false-positive rule: the cards score `prediction_short` (so under 10% flagged still counts as Human), while the accuracy post says "any human-written segment that is flagged as AI-generated or AI-assisted — even if it is a small fraction of the total text — is reported as a false positive". (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1); [Is Pangram accurate?](https://www.pangram.com/blog/is-pangram-accurate)

**Determinism and context dependence**
- **[4.0]** "Predictions for the same text in different contexts may also be inconsistent. For example, a section of a paper run in isolation may receive a different prediction than it does within the full context of the paper." (opened) — [Technical Report §6 Limitations](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[4.1]** Small edits still flip the verdict in 0.15% of 29,103 tested pairs (1.08% on 4.0). (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)

### Inferences
- **Coverage is by characters, not words,** and is assigned in whole sentences. Long sentences weigh more than short ones.
- **Headings and list items are not their own unit unless a blank line or terminal punctuation closes them.** A title with no full stop and no blank line after it is fused into the first sentence. A blank line makes it a one-line "sentence", which is then too short to stand alone and is absorbed into its neighbour's label by the minimum-run merge. Whitespace layout therefore changes segmentation, which the pasted-text versus PDF versus RTF routes will not reproduce identically.
- **The CRF favours long uniform runs.** Label changes are penalised unless the mixed-authorship head fires, and short runs are merged away. Once a region tips to AI the decoder tends to extend it, which is why public flags on human text often read 80–100% (the 4.0 readings in the handoff were 83%, 90.85% and 100%). Flags on human text are likely bimodal: tiny fragments or near-total.
- **Excerpt boundaries matter.** Every token's score averages the windows that contain it, and the last window is re-anchored to the document end, so the same 750 words score differently alone than inside a longer scan. The bounty requires the exact submitted passage to score ≥ 75%, so a flagged region found inside a long document must be re-scanned as a stand-alone excerpt.
- **Results are presumably deterministic for identical text on one model version** (the only randomness statement is the deterministic tie-break), but a pinned selector can silently move between minor versions, so the `version` field or the report's version label must be recorded with every scan.
- A window is 512 tokens (roughly 350–400 English words), so a 750-word English passage is covered by about three to five overlapping windows; token-heavy scripts such as Hindi will need more windows per word.

### Gaps
- Numerical values of λ, γ, L_min in tokens, and the calibration weights are not published for 4.0 or 4.1.
- No explicit statement that results are deterministic, and none that dashboard, API and extension share identical preprocessing. I found no documentation of any difference between them beyond input conversion.
- How the dashboard counts "words" (the handoff saw inflated counts for Devanagari) is not documented.
- How the dashboard's on-screen "AI-generated" and "AI-assisted" percentages are rounded from the fractions is not documented.

---

## 5. Failure modes Pangram admits, and what independent reports add

### Takeaway
Pangram repeatedly names the same weak spots: short text, text not in complete sentences, lists and formatted data, templates, manuals and instructions, recipes, poetry, reference sections, maths, machine translation, and domains rare in online corpora. For long natural prose its published tables point to academic writing and how-to articles (4.0 data); a rejected training variant also concentrated errors in academic writing and ESL essays, though the shipped 4.1 scored 0 of 15,420 on ESL essays. Independent pre-2022 tests of the 4 series found almost nothing, and what they found was lists and formatted data.

### Cited Findings

**Pangram's own statements**
- **[4.1]** Out of scope, "for which Pangram can produce less reliable results": "code, markup, or Markdown text; tables of contents and reference sections; templated or automated writing; AI translations, such as from Google Translate; instructions, recipes and technical manuals; text dominated by mathematical notation; and figure text like axis labels or tabular data". (opened) — [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)
- **[4.1-era]** The accuracy post's limitations list adds "Document front matter, including tables of contents and title pages", "Document back matter, like indices or reference lists" and "Highly formatted text, like poetry or recipes", and recommends "additional scrutiny" for poetry. (opened) — [Is Pangram accurate?](https://www.pangram.com/blog/is-pangram-accurate)
- **[4.1-era]** Short text: "Pangram's false-positive rate on text between 50 and 100 words is around 0.02%, or roughly 1 in 5,000". (opened) — [Is Pangram accurate?](https://www.pangram.com/blog/is-pangram-accurate)
- **[Oct 2026]** Spero: "most of the false positives we see are in the 50- to 100-word range where Pangram just has a lot less data. It's more making an educated guess". (opened) — [Big Think interview](https://bigthink.com/?p=597786)
- **[3.3]** Stronger wording than later cards: "Bullet point lists, instructions and technical manuals, tables of contents, reference sections, templated or automated writing, and dense mathematical equations are more susceptible to false positives than other domains." (opened) — [Pangram 3.3 model card](https://www.pangram.com/research/model-card/pangram-3-3)
- **[3.3]** Machine-translated human text: "Academic Writing, Google Translated" FPR 0.17% (N 600), about 8x the untranslated academic rate. (opened) — [Pangram 3.3 model card](https://www.pangram.com/research/model-card/pangram-3-3)
- **[pre-4]** "we recommend against screening things like short bullet point lists and outlines, math, very short (e.g. single sentences) responses, and extremely formulaic text such as long lists of data, spreadsheets, template based writing, and instruction manuals." (opened) — [All About False Positives](https://www.pangram.com/blog/all-about-false-positives-in-ai-detectors)
- **[pre-4]** A past training failure shows the model can latch onto formatting: when Wikipedia was first added, the model "would just look at the formatting of the name" (IPA pronunciation strings reformatted in the dataset) "and then conclude based on the formatting whether the document was AI or human". (opened) — [All About False Positives](https://www.pangram.com/blog/all-about-false-positives-in-ai-detectors)
- **[4.0]** Definitional carve-outs: an LLM "can simply memorize and reproduce human text, either from its training set or from its context window" and can give single-answer facts; both "must be considered out of scope". Pangram "exclude[s] cases where the model verbatim parrots human-authored text; for example, quoting from the context window, reciting memorized content". (opened) — [Technical Report §3.1](https://www.alphaxiv.org/abs/2607.pangram-4.md); [Pangram 4 technical blog post](https://www.pangram.com/blog/pangram-4-technical)
- **[4.0]** Limitations: "its estimates are statistical"; predictions are "to some degree a black box"; context inconsistency (quoted in section 4); and "Pangram 4 does not account for people who intentionally write like LLMs or who have absorbed elements of LLM style into their writing". (opened) — [Technical Report §6](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[4.0, rejected design, not the shipped model]** In an ablation where humanizer-head gradients reached the backbone, false positives concentrated in "academic writing and ESL essays"; Pangram shipped the stop-gradient version to avoid this. (opened) — [Technical Report §4.1](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[general]** Pangram says it does not use perplexity, and attributes the classic "Declaration of Independence / Bible flagged as AI" failure to perplexity detectors, because LLMs "read the Declaration of Independence thousands of times". (opened) — [How does Pangram work?, 17 Jul 2026](https://www.pangram.com/blog/how-does-pangram-work); [Big Think interview](https://bigthink.com/?p=597786)
- **[Nov 2026]** Pangram's call for new evaluations lists what it considers untested: "newly scanned historical documents", "technical writing, math equations, or code", "different languages", writing "of different genres or types", and speech-to-text output. (opened) — [A call for new Pangram evaluations, 6 Nov 2026](https://www.pangram.com/blog/a-call-for-new-pangram-evaluations)
- **[Nov 2026, model version not stated in the post]** Bounty announcement: the first qualifying text was Tao Lin's poem "i went fishing with my family when i was five", "a text that repeats the same line four thousand times. With those four thousand lines included, the poem was incorrectly classified by Pangram as 100% AI"; the finder took 17 days from 28 October; rules were then changed "to exclude repetitive text". (secondhand: tweet text read from a third-party mirror copy saved by a parallel researcher; x.com itself not opened) — [Max Spero on X, 30 Nov 2026](https://x.com/max_spero_/status/2127543031503179814)

**Independent reports**
- **[4.0]** Neurodiversity study (6 Sep 2026): on 89,903 pre-2022 documents Pangram 4 had one detection (0.0011%, as Pangram summarises it). "Looking at the 14 flagged document segments from Pangram 4.0 revealed that 11 of the 14 flagged windows were blobs of formatted and unformatted data and lists, not stylistic prose. For example, the single Pangram 4 pre-2022 detection was a Reddit post detailing combinations of inputs used for the video game Street Fighter V." 4.0 and 3.3.2 were "nearly identical" on pre-2022 false positives. (opened) — [Is AI detection software biased against autistic writers?](https://dispatchesfromtheautismwars.substack.com/p/is-ai-detection-software-biased-against); Pangram's summary: [Is Pangram accurate?](https://www.pangram.com/blog/is-pangram-accurate)
- **[version not stated; dated 15 Jul 2026, before 4.0's release]** VeryFinePrint scanned 45 never-digitized print books, 2,883,616 words in 8,029 segments (average 359 words). The only non-human segments (three "AI assisted", one "AI") were all OCR hallucinations: Mistral OCR "hallucinated entire tables onto blank pages". The same author reports no detections on pre-ChatGPT RoyalRoad fiction. (opened) — [Scanning for Pangram errors](https://veryfineprint.substack.com/p/scanning-for-pangram-errors)
- **["Pangram 4", minor version not stated in the paper]** UW/Berkeley crawl study, new detail beyond the handoff: the widely quoted 4.5% (English-only) and 28.5% (bilingual) control-period false-positive rates, and the remark that "False positives also cluster within domains, consistent with the detector's being triggered by site templates", describe the **open-weight Open Pangram checkpoint (Llama-3.2-3B)**, not the commercial model. Commercial Pangram 4 "flagged only 2" of 20,100 control pages, "neither among the 1,593 the open model flagged, and on those 1,593 pages it assigned no segment to AI or AI-assisted writing". (opened) — [arXiv 2610.36631v1 §4.2.3–4.2.4](https://arxiv.org/html/2610.36631v1)
- **[4.0 and 3.x]** UChicago benchmark (pre-2020 human text from six public datasets): Pangram 4 0 / 7,968 and Pangram 3 0 / 7,964 human controls flagged at the default threshold. (opened, as reproduced in the report's Table 19) — [Pangram 4 Technical Report, Table 19](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[4.0]** Epoch AI style-imitation benchmark: 0 / 495 human passages flagged under strict verdicts. (opened) — [Technical Report, Table 23](https://www.alphaxiv.org/abs/2607.pangram-4.md)
- **[version not stated; 17 Sep 2026, i.e. 4.0 period]** A LessWrong user posted a short formal workplace note (meeting summary about Splunk and ServiceNow requirements) and said the result "does not simply demonstrate a false positive, it also reflects significant instability when exposed to minor, nonconsequential edits", calling Pangram "weaponization against formal writing styles". Short, recent, self-reported, no report link. (opened) — [LessWrong shortform via GreaterWrong](https://www.greaterwrong.com/posts/CRYqGwXY2repYbpco/matthew-yotko-s-shortform)
- **[3.3.2]** NBER dissertation study: "across roughly 126,000 dissertations filed between 2019 and 2022, Pangram flags a total of six abstracts as AI-generated", which the authors read as "a false positive rate of less than 0.01%"; abstracts by students from non-English-speaking countries in 2019–2022 were flagged "at a 0% rate". These are abstracts (short), scored with "the Pangram v3.3.2 model"; the six are not identified. (opened) — [NBER working paper w35859](https://www.nber.org/system/files/working_papers/w35859/w35859.pdf)
- **[3.3.2]** Stanford state-courts study used "Pangram 3.3.2" and calibrated on each court's 2020–2021 human-written complaints by choosing thresholds on a continuous score, so it reports no native Pangram false-positive count on pre-2022 filings. (opened) — [Detection Objection](https://dho.stanford.edu/wp-content/uploads/GenAI_Courts.pdf)
- **[3.2]** An evasion write-up found detection unreliable below about 200 words and advised not trusting results under 250 words; the author states the post "only applies to Pangram versions 3.2 and earlier" and that "Pangram 4... is extremely good". (opened) — [LessWrong: Pangram AI detection software can be evaded](https://www.lesswrong.com/posts/hrpQxfYvF6CBGWfJX/pangram-ai-detection-software-can-be-evaded)
- **[4.0]** The LessWrong post "we underestimate the weaknesses of pangram" has been removed ("not allowed... deleted or moved back to the author's drafts"); only comments remain. A commenter reports about 5,000 words of their own AI-edited writing labelled about 30% AI-Generated by 4.0. That is AI-assisted 2026 text, not old human text. (opened, comments only) — [GreaterWrong mirror](https://www.greaterwrong.com/posts/qEjSaKxxLrpeHfiZG/we-underestimate-the-weaknesses-of-pangram)
- **[4.0]** A critic (19 Oct 2026) argues the technical report gives too little information about the million human test texts and that perfect zero-false-positive results "usually point to something wrong with the evaluation setup"; no counter-examples are supplied. (opened) — [Mystery AI Hype Theater 3000 newsletter](https://buttondown.com/maiht3k/archive/pangram-is-not-an-oracle/)
- **[4.0]** Fast Company is reported to say that when a pre-2022 document is flagged, Pangram generates a "synthetic mirror" of it, and that 4.0's rate is 1 in 24,000 versus 1 in 10,000 for Pangram 3. (secondhand; the page returned HTTP 403) — [Fast Company](https://fastcompany.com/91598497/pangram-is-here-to-call-out-your-ai-slop-habit)

### Inferences
- **Every documented flag on genuinely old text falls in a category the bounty excludes or that fails gzip:** extreme repetition (Tao Lin), lists of formatted data (Street Fighter inputs), tables. The admitted weak spots (lists, templates, manuals, recipes, short poems) overlap heavily with "unnaturally formulaic/repetitive". The useful target is the narrow band of text that shares the triggering property while still being natural prose.
- **Candidate properties, ranked by how well the sources support them:**
  1. *Formal, impersonal, low-voice expository prose in full sentences* (academic writing is the top 4.0 mainstream prose domain by rate, 0.019% or about 12 documents; a rejected training variant pushed errors into the same register; "formal writing styles" is the recurring independent complaint). Against it: Pangram 3.3.2 flagged only six of about 126,000 pre-2023 dissertation abstracts.
  2. *Instructional/how-to prose written as continuous sentences, not bullets* (how-to has the most flagged documents by count on 4.0; "instructions and technical manuals" is on every out-of-scope list).
  3. *Human translations and translated academic prose* (machine-translated academic text was 8x worse on 3.3; AI translation is newly listed out of scope on 4.1). Machine translation is ineligible, but pre-2022 human translationese has the same surface regularity. This is a hypothesis; no source tests human translations.
  4. *Portuguese* (highest 4.1 language, about 6 documents), with the caveat that eight Portuguese scans in the handoff were clean.
  5. *Domains rare in open training corpora* (Pangram says rarity raises risk), such as trade manuals, standards commentary, house-style corporate or government guidance that exists only as PDFs.
- **Poor bets:** canonical and famous texts (unit-tested); mainstream fiction and news (0.000–0.003%); ESL student essays (0 / 15,420 on 4.1); anything short; generic old books (2.9M words clean, though on a pre-4.0 model).
- The 4.0 red-team agent already swept "historical and contemporary literature, official and legal records, patents and filings, public minutes, engineering and incident records, medical reports, field notes, learner writing, and interviews" for 24 hours with zero hits. Those categories overlap much of what the handoff tested, and its 58 clean results are consistent with that.
- The "people who have absorbed LLM style" limitation only helps post-2022 text. The pre-2022 analogue is prose that LLMs later over-imitated: polished, balanced, signposted, upbeat explanatory writing (marketing explainers, corporate thought-leadership, self-help, study guides). Pangram's mirrors are generated from topics, so a human text that already reads like a generic "article about X" is closest to its own mirror. No source quantifies this.

### Gaps
- No source gives a single reproducible example of 4.1 flagging ≥ 75% of a natural-prose, pre-2022 passage of 750+ words. I found none beyond those in the handoff.
- The two UW control-crawl flags remain unidentified; the paper does not publish per-page outputs.
- No test of pre-2022 human translations, translated academic prose, or pre-2022 "SEO/content-marketing" prose on 4.1 was found.
- Founder posts on X and Hacker News about specific 4.1 failure modes were not retrievable by search; only the bounty announcement text and the Big Think and CJR interviews were read. The CJR piece contains no failure-mode statements.
- The NBER/BFI paper (Jabarian and Imas) was not opened; its "error rates increase slightly on short passages" finding is secondhand and concerns Pangram 3.
- Pangram's research library lists 52 studies over five pages; I read only the first page of titles and opened three (UW crawl, state courts, dissertations). The two with pre-2022 controls on long formal text both used 3.3.2, not 4.x. Unopened and possibly relevant: SnapJudge on math-heavy scientific text ([arXiv 2610.21062](https://arxiv.org/abs/2610.21062)), the American-newspapers study ([ACL 2026](https://aclanthology.org/2026.acl-long.663/)), and pages 2–5 of the [library](https://www.pangram.com/research). Any of them that publishes per-document 4.1 output on pre-2022 controls would be a direct source of candidates.

---

## 6. Free ways to obtain a 4.1 result

### Takeaway
The documented free route is the Free plan: 20 credits per day, one credit per 100 words rounded up, so up to 2,000 words a day with no payment method, usable in the dashboard and through the browser extension's text scanner. It needs an account and login. There is no documented free API tier, no login-free demo, and the open-weight "Open Pangram" models are a different, far less accurate detector.

### Cited Findings
- **Free plan:** "The Free plan lets you use Pangram with no payment method required." Includes "20 credits per day — enough to scan up to 2,000 words daily", 3 image scans per day, AI-assistance detection, 20+ languages, file and scanned-document upload, and scanning individual social posts. (opened; page last reviewed 24 Jul 2026) — [What do I get with a free account?](https://www.pangram.com/knowledge-hub/what-do-i-get-with-a-free-account)
- **Credit arithmetic:** "One credit equals 100 words, rounded up to the next 100. So a 99-word scan uses 1 credit, and a 101-word scan uses 2 credits." "A plagiarism check costs 5 credits per scan." Credits refresh "daily on the Free plan, monthly on paid plans". Individual: 3,000 credits/month; Professional: 15,000/month. (opened) — [What is an AI detection credit?](https://www.pangram.com/knowledge-hub/what-is-an-ai-detection-credit)
- **Login required:** "You need a Pangram account and must be logged in"; text must be at least 50 words. (opened) — [How to scan a text for AI](https://www.pangram.com/knowledge-hub/how-to-scan-a-text-for-ai)
- **Browser extension (Chrome and Firefox):** requires "An active Pangram account"; "A free Pangram account allows you to use the Text Scanner feature (select text and right-click to scan)"; feed scanner and Google Docs integration are paid. (opened) — [What is the Pangram Chrome extension?](https://www.pangram.com/knowledge-hub/what-is-the-pangram-chrome-extension); [Feed Scanner page](https://www.pangram.com/solutions/chrome-extension)
- **Paid-plan trial:** Individual plan "Start 7-day free trial... $0 for 7 days, then $20 per month", "Scan up to 300,000 words... per month"; the $10 monthly API credit is "not included for trials". "All paid seat plans include a 7-day free trial." Starting it is a purchase flow. (opened) — [Pricing](https://www.pangram.com/pricing); [Subscription tiers](https://www.pangram.com/knowledge-hub/pangram-subscription-tiers)
- **API:** pay-as-you-go only, "Text (Pangram 4.1): $0.05 per 100 words", bulk API 20% cheaper, prepaid credits "$5–$2,000". "API access isn't part of the Free, Individual, or Professional plans" (although Individual includes $10 and Professional $200 of API credit monthly). No free API trial is documented. (opened) — [Pricing](https://www.pangram.com/pricing); [API page](https://www.pangram.com/solutions/api); [Developers plan](https://www.pangram.com/knowledge-hub/what-is-pangrams-developers-plan)
- **MCP server:** "Usage is billed to your API credit balance, not your dashboard scan balance." Not free. (opened) — [Pangram MCP](https://www.pangram.com/solutions/mcp)
- **Research grants:** "Free API credits for academic, nonprofit, and industry researchers"; noncommercial academic projects "may qualify"; evaluation grants carry "no publishing terms". Requires an application. (opened) — [Published research](https://www.pangram.com/research); [A call for new Pangram evaluations](https://www.pangram.com/blog/a-call-for-new-pangram-evaluations)
- **Reading other people's results is free:** shared report links show "the scan overview and segment details without having to create a Pangram account"; API users can mint them with `public_dashboard_link`. (opened) — [How to share a result](https://www.pangram.com/knowledge-hub/how-to-share-an-ai-detection-result); [API docs](https://docs.pangram.com/api-reference/ai-detection)
- **Open Pangram is not 4.1:** two EditLens-based open-weight models released 24 March 2026 under CC BY-NC-SA 4.0 that "can be run on a MacBook". In the UW study the Llama-3.2-3B checkpoint falsely flagged 4.5% of English-only and 28.5% of bilingual pre-2022 pages, and commercial Pangram 4 flagged none of the 1,593 pages it flagged in the validation subsample. (opened) — [Introducing Open Pangram](https://www.pangram.com/blog/introducing-open-pangram); [arXiv 2610.36631v1](https://arxiv.org/html/2610.36631v1)
- **Version identification:** the API response carries `version` ("4.1" or "4.0"). Pangram 3 was scheduled for deprecation on 30 September 2026. (opened) — [API docs, Models](https://docs.pangram.com/api-reference/models); [Introducing Pangram 4](https://www.pangram.com/blog/introducing-pangram-4)

### Inferences
- A 750–800-word passage costs 8 credits, and 801–900 words costs 9, so the Free plan covers two bounty-length scans per day (16–18 of 20 credits), or one scan up to 2,000 words. A second free account would be a separate decision for the user and may conflict with Pangram's terms, which I did not read.
- A free-plan scan made through the extension produces a shareable report link, which is the artefact the bounty form needs, provided the report shows model 4.1.
- Open Pangram is useless as a free pre-filter for 4.1: its flags and the commercial model's flags did not overlap at all in the one published comparison. This matches the handoff's record of a different detector's top ten picks all scoring human.
- The cheapest evidence remains other people's public report links and research datasets with per-document 4.1 output, which cost nothing to read.

### Gaps
- No page states which model the Free plan or the extension serves. Pricing names 4.1 only for the API; I infer, but could not confirm, that the dashboard free tier is 4.1 after the 3.x deprecation and the 4.1 dashboard change.
- No documented public bot, demo box or no-login checker was found on pangram.com or in the docs. Third-party bots exist (the handoff's pangrambot dataset) but are not documented by Pangram.
- I did not read the Terms of Service, so limits on multiple accounts, automated use of the free tier, or use for bounty hunting are unknown.
- The free-account page was "last reviewed" 24 July 2026, five days before Pangram 4 and its per-100-word billing launched; the credit page carries the same date. Their 20-credits-per-day figure agrees with the pricing page's per-100-word model, and an independent guide repeats "2,000 words a day" ([CASRAI guide](https://www.casrai.org/guides/pangram), opened), but the live limit should be confirmed in the account.
