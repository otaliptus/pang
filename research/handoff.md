# Pangram 4.1 bounty research handoff

**Private · 1 December 2026**

## Prompt for the next model

Help me privately find one eligible Pangram 4.1 false positive. Start with an existing report or per-document result that explicitly identifies version 4.1. Look for an identifiable passage already flagged and trace its wording back to a dated publication on or before 31 December 2021. Read the research notes, FOSDEM results, local detector comparison and full JSON evidence log in this file before repeating any checks. I have dropped Fusion 360.

For each candidate, show the model version, document-level AI and AI-assisted percentages, source edition and archive date. Match at least 750 consecutive words against the historical original. Track the first and last words, compare the whole span, and run the Python 3.15 gzip check on the exact UTF-8 bytes. If a mixed document contains a concentrated flagged passage, use the highlights to locate a natural contiguous excerpt and verify that excerpt independently on 4.1.

Start with free public evidence. Use existing credits sparingly once you have evidence of a 4.1 flag on a specific passage and access to my account. If you have no detector access, report which evidence you could verify. Treat the FOSDEM table as a word-count inventory. Its rows have no verified 4.1 score in this handoff. Keep the research private. Leave outreach, purchases, sharing and submission to me. A hit requires the exact historical passage to score at least 75% combined and reach a gzip ratio of 0.25. For a hit, give me the exact text, primary source, dated proof, local word count, detector word count, hash, compression result and report link. If you cannot verify a hit, give me the strongest specific lead, the evidence you found and the precise piece that is still missing.

## Research status

**Private research handoff, 1 December 2026.** The evidence log contains 58 distinct Pangram 4.1 reports from this search. Every one returned 100% human. Several were short diagnostic tests. No qualifying passage has been verified or submitted. The user paused paid testing and asked the next model to work from existing 4.1 flags.

## What counts as a win

- Use **at least 750 consecutive words** from one human-authored work. The exact wording submitted must have been published on or before **31 December 2021**. Confirm the date of the edition or translation containing those words. Preserve spelling, punctuation and order. The rules exclude machine-generated or machine-translated text and unnaturally formulaic or repetitive material.
- On that exact passage, Pangram 4.1 must report **AI-generated coverage + AI-assisted coverage ≥ 75%**. The report must identify model 4.1. A window’s confidence score, an “AI” headline, or a score for a different length cannot establish that the submitted passage qualifies. [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)
- The gzip ratio must be **at least 0.25**. With the final passage as a string called `text`, use Python 3.15 defaults and calculate `b = text.encode('utf-8')` followed by `len(gzip.compress(b)) / len(b)`. Record a SHA-256 hash of those same bytes. An archive capture, dated print scan or fixed publisher version should support a word-for-word comparison.
- The first eligible submission by form timestamp wins. The supplied rules give a deadline of **31 March 2027, anywhere on Earth**. Pangram funds US$2,500 and independent backers pledged a further US$1,600. Verify the current terms and eligibility before any eventual claim. [Organizer’s announcement](https://x.com/max_spero_/status/2127543031503179814)

**Budget and privacy.** The account started with 3,000 credits. The last visible balance was **2,330** on 1 December. The 670-credit difference includes account activity outside these recorded scans. Check the live balance before spending. The user wants private research and careful use of existing credits. Outreach, public sharing, a bounty submission or a purchase require a separate request from the user.

## What has already been tested

The counts below refer to distinct private reports, including shorter diagnostic scans. All returned 0% AI-generated and 0% AI-assisted. The full JSON evidence log at the end of this file holds the individual results, passage identifiers and links. Private links may require the account that ran the scan.

- **9 early checks.** Three archived web articles, five excerpts from Aquinas, Hugo, Gertrude Stein and Hannah Glasse, and a 76-word quotation from Philippe Pango. The short quotation leaves the longer Pango claim unresolved.
- **27 literature, revision and technical checks.** Eight checks included Čapek, Pessoa, Turing and Searle. Nine covered human revisions, teaching samples and plain-language guidance. Six tested other Tao Lin and David Chalmers passages. Four more examined Hindi, Urdu, Ukrainian and Portuguese editions. The user separately reported that Thomas Bernhard did not work.
- **15 modern Portuguese, Indian and Nigerian checks.** Topics included Brazilian marketing and agriculture, Mozambican budget analysis, Hindi reporting, an Indian civil-service essay, Nigerian interviews, court judgments and a university lecture. Searching for “delve” produced no verified lead. [Example private report](https://www.pangram.com/history?id=bbb7fdd9-27bd-4569-a1b0-e916c049415b&resultType=text)
- **6 CAD and archival checks.** Five Fusion 360 guides from 2016–2018 scored 0%. The oft-cited 83% public scan used 4.0, covered 537 words and contains wording found in a 2026 cross-post. The 2018 text differs. The sixth check was a 2021 bridal-hair article. Its 742-word body had scored 100% AI on 3.3.2. With its original eight-word title, 4.1 called the complete passage human. The user has closed the Fusion lead. [Public CAD report](https://www.pangram.com/history/d55c1ef0-5c7a-4b13-89e2-322b55c74067?ucc=bx2WphneFin) / [2018 edition](https://ansonbiggs.medium.com/biggest-rules-of-modeling-in-fusion-360-1b112784eb7b) / [2026 edition](https://dev.to/misterbiggs/simplifying-fusion-360-for-beginners-3od4) / [Bridal-hair report](https://www.pangram.com/history?id=5d4e08d4-2b43-4ebb-9939-0287ee9ecac6&resultType=text)
- **1 NIST check.** Benchmark sample C082 identifies 562 words from section 5 of SP 800-63-3. Its 4.0 readings were 100% and 90.85% combined coverage. The logs omit the excerpt boundaries. I tested the full section from NIST’s June 2017 revision. The source contained 2,708 whitespace-counted words with a gzip ratio of 0.321. Pangram displayed 2,745 words and 100% human on 4.1. The dashboard estimated 27 credits. [Benchmark rows](https://github.com/petersmithai/ai-detection-benchmark/blob/705576ecf461f141db07a8910ffb5a464b66bc18/data/cycles/2026-08/run-logs/pangram.csv) / [2017 source](https://github.com/usnistgov/800-63-3/blob/ec36bfc178e30d5b4cc45a1d0cbcc1733ba5d985/sp800-63-3/sec5_DIRM.md) / [Private 4.1 report](https://www.pangram.com/history?id=64519623-c98f-45fe-8c82-0029973cdfd2&resultType=text)

## Leads and their missing evidence

**Pangram’s model card.** The vendor reports 70 false positives in 781,981 human English samples and 33 in one million multilingual samples. Its evaluation counts a mixed label as an error. The card gives aggregate counts. To advance, locate a public release that connects a specific 4.1 result to source text, coverage and a dated record. [Model card and evaluation definitions](https://www.pangram.com/research/model-card/pangram-4-1)

**University of Washington crawl study.** Visokay and colleagues found two commercial Pangram 4 flags among 20,100 control pages from 2019–2021. Samples were capped at 750 words. The public paper did not identify those two records, their exact lengths, combined percentages or a 4.1 version. Check for a public replication release containing WARC IDs and per-page outputs. The user declined private contact with the authors. [Study and control-crawl results](https://arxiv.org/html/2610.36631v1#S4.SS2.SSS3)

**Named literary leads.** Philippe Pango’s *Ô dieux* appeared in 2016. A report of 66% on longer material lacks the exact input and model version. A 2018 library acquisition establishes the book’s existence. A November columnist reported about 30% on an unspecified excerpt of Vargas Llosa’s *La ciudad y los perros*. Neither claim supplies a reproducible 750-word selection. Revisit only if the original report or exact excerpt becomes public. [Pango catalogue record](https://www.ascleiden.nl/content/new-acquisitions-week-44-2018) / [Vargas Llosa account](https://pausaambar.com/pangram-y-la-duda-pirata/)

**A genuine 4.1 flag with the wrong date.** An IETF presentation identifies the model and the flagged email by Message-ID. The matching archive dates it to 20 August 2026, and the text discusses changes made in that thread. No pre-2022 match was found. The earlier bounty winner, Tao Lin’s 2006 whale poem, has the opposite problem. The organizer reports a gzip ratio of 0.04 for its first 750 words. [IETF report](https://datatracker.ietf.org/meeting/127/materials/slides-127-genarea-ai-generated-text-on-ietf-mailing-lists-00) / [Matching archived email](https://mailarchive.ietf.org/arch/msg/scitt/WqjuPVK3SAYIDJ-6sFb4YJUeg88/)

**Prior dataset work.** WildAI yielded three old-score threshold rows in 60,000 pre-2022 documents. None became a verified 4.1 hit. In the alphaXiv release, all 99 papers with pre-2022 arXiv IDs had zero combined coverage. An independent researcher also reported that all ten approximately 780-word passages selected from 273,122 candidates by a different detector came back human on Pangram. The ledger records additional datasets already checked. [WildAI data](https://huggingface.co/datasets/pangram/WildAI-monthly) / [alphaXiv results](https://huggingface.co/datasets/woog/alphaxiv-pangram-results) / [Independent search](https://huggingface.co/lhallee/ai-vs-human-checker)

## FOSDEM talk schedule audit

**25 pre-2022 talk entries exceed 750 words.** Ten exceed 750 within the description alone. The 2022–2026 schedules add ten entries above 750. No measured entry landed on exactly 750 under the counting method below. This audit used zero Pangram credits. A 4.1 score for any FOSDEM passage remains unverified.

### A reproducible historical passage

**Urbit: the personal server** was scheduled for 3 February 2018. Its description contains **775 words in 15 consecutive paragraphs**, following the short abstract. The complete HTML from the Wayback capture dated **24 October 2021 at 12:30:41 UTC** matched the official archive page byte for byte. The description opens with “The internet has lost its way.” and ends with “build it right this time.” Use the entire description as a natural excerpt. [Official talk page](https://archive.fosdem.org/2018/schedule/event/urbit/) · [Dated Wayback capture](https://web.archive.org/web/20211024123041/https://archive.fosdem.org/2018/schedule/event/urbit/)

To reproduce the checked bytes, decode the official HTML as UTF-8. Select the 15 direct `p` children of `div.event-description` in document order. For each paragraph, join its whitespace-separated visible words with single spaces. Join the paragraphs with two LF characters and encode as UTF-8 without a trailing newline. Both whitespace counting and the inventory counting method give 775.

| Check on that exact description | Result |
|---|---|
| UTF-8 length | 4,722 bytes |
| Python 3.15.2 default gzip length | 2,198 bytes |
| Compressed / original | 0.465481 (minimum 0.25) |
| SHA-256 | `24068ab3ecfe5060a66f4ecf6fa3f7f7f4ca156b2bc2956f47b225bfbe9d3f2c` |
| Pangram 4.1 document coverage | Unknown |

### What was counted

I checked all 26 completed editions from 2001 through 2026. For 2012–2026 I read all 10,955 event records in FOSDEM’s annual schedule XML, including records with empty descriptions. I cross-checked the per-year totals against a public event catalogue and compared each threshold match and the borderline entry with its official HTML page. For 2007–2011 I followed the archived event and track indexes and checked 1,369 individual event pages. For 2001–2006 I reviewed 316 accessible pages across the early sites, including schedules, topics, speakers, tutorials and developer rooms. Where a room page exceeded 750 words I split it at individual talk boundaries. I found no over-750 talk in the surviving material before 2015. For 2002, I also recovered the 5 February speaker directory and checked all 16 linked pages. Even the longest whole page, including its biography, had only 599 words. Some early talks survive only as grid listings, so their original descriptions cannot all be assessed. [2002 speaker directory snapshot](https://web.archive.org/web/20020205075401/http://www.fosdem.org:80/speakers/) [FOSDEM archive directory](https://archive.fosdem.org/2022/archives/) · [Example annual schedule XML](https://archive.fosdem.org/2021/schedule/xml) · [Early archive coverage notes](https://github.com/pietroppeter/tabelline/blob/main/docs/stories/data/fosdem/README.md)

The count covers each event’s published abstract and description in order. I removed HTML markup, normalized whitespace, collapsed exact field duplication or overlapping ends, and counted whitespace-delimited tokens containing at least one letter. Bare web URLs, standalone numbers and punctuation do not count. Titles, subtitles, speaker bios, schedule details, separate link lists, interviews, slides and transcripts are outside the count. Inside the description, headings, bullet text and code identifiers can contribute words. An entry total establishes length. For a bounty test, inspect the specific passage for continuous natural writing.

### Pre-2022 entries over 750 words

The **Description** column shows when the speaker’s longer text clears the threshold on its own. A dash in the **Abstract** or **Description** column means the field was empty. Links open the archived entry.

| Edition | Schedule entry | Abstract | Description | Total |
|---|---|---:|---:|---:|
| 2015 | [PicoTCP on Mobile Ad Hoc networks](https://archive.fosdem.org/2015/schedule/event/picotcp_networks/) | 97 | 877 | **974** |
| 2015 | [Open source home automation](https://archive.fosdem.org/2015/schedule/event/home_automation/) | 177 | 617 | **794** |
| 2016 | [Peer to Peer Realtime with Blockchains](https://archive.fosdem.org/2016/schedule/event/blockchains/) | 160 | 843 | **1,003** |
| 2016 | [Yocto and IoT - a retrospective](https://archive.fosdem.org/2016/schedule/event/iotyocto/) | 72 | 858 | **930** |
| 2017 | [Webpush notifications for Kinto](https://archive.fosdem.org/2017/schedule/event/python_kinto/) | 43 | 876 | **919** |
| 2017 | [GPU-Enabled Polyphase Filterbanks](https://archive.fosdem.org/2017/schedule/event/gpupfb/) | 163 | 653 | **816** |
| 2017 | [From TRL to MRL: Assessing Open Source Project Market Readiness](https://archive.fosdem.org/2017/schedule/event/open_source_market_readiness/) | 165 | 589 | **754** |
| 2018 | [Urbit: the personal server](https://archive.fosdem.org/2018/schedule/event/urbit/) | 125 | 775 | **900** |
| 2018 | [Next Generation Internet Initiative](https://archive.fosdem.org/2018/schedule/event/next_generation_internet/) | 157 | 712 | **869** |
| 2018 | [Reimagining EDSAC in open source](https://archive.fosdem.org/2018/schedule/event/edsac/) | 108 | 656 | **764** |
| 2019 | [Preserving numerical algorithms](https://archive.fosdem.org/2019/schedule/event/retro_preserving_algorithms/) | 324 | 619 | **943** |
| 2020 | [RFC 1984](https://archive.fosdem.org/2020/schedule/event/dip_rfc1984/) | 507 | 802 | **1,309** |
| 2020 | [A tool for Community Supported Agriculture (CSA) management, OpenOlitor](https://archive.fosdem.org/2020/schedule/event/openolitor_community_supported_agriculture/) | 87 | 944 | **1,031** |
| 2020 | [ERASER: Early-stage Reliability And Security Estimation for RISC-V](https://archive.fosdem.org/2020/schedule/event/riscv_eraser/) | 581 | 406 | **987** |
| 2020 | [Heads OEM device ownership/reownership : A tamper evident approach to remote integrity attestation](https://archive.fosdem.org/2020/schedule/event/firmware_hodorateatria/) | 394 | 481 | **875** |
| 2020 | [HPVM: Extending LLVM For Compiling to Heterogeneous Parallel Systems](https://archive.fosdem.org/2020/schedule/event/llvm_hpvm/) | 171 | 701 | **872** |
| 2020 | [Rustifying the Virtual Machine Introspection ecosystem](https://archive.fosdem.org/2020/schedule/event/rust_vm_introspection/) | 358 | 461 | **819** |
| 2020 | [RedWax - trust only yourself](https://archive.fosdem.org/2020/schedule/event/redwax_trust_only_yourself/) | 230 | 588 | **818** |
| 2020 | [Open ESP](https://archive.fosdem.org/2020/schedule/event/riscv_openesp/) | 136 | 679 | **815** |
| 2020 | [CoffeeBeam](https://archive.fosdem.org/2020/schedule/event/beam_coffeebeam_beam_vm_android/) | 107 | 701 | **808** |
| 2020 | [Rusty instruments](https://archive.fosdem.org/2020/schedule/event/rust_muses/) | 109 | 692 | **801** |
| 2021 | [The Fuzion Language](https://archive.fosdem.org/2021/schedule/event/fuzionlang/) | 166 | 2844 | **3,010** |
| 2021 | [An Open-Source Framework for Developing Heterogeneous Distributed Enclave Applications](https://archive.fosdem.org/2021/schedule/event/tee_sancus/) | 116 | 863 | **979** |
| 2021 | [Reverse-engineering as a crossroads for investigation, science and open tools and technologies](https://archive.fosdem.org/2021/schedule/event/open_research_reverse_engineering/) | 113 | 828 | **941** |
| 2021 | [EESSI: One Scientific Software Stack to Rule Them All](https://archive.fosdem.org/2021/schedule/event/eessi/) | 367 | 507 | **874** |

**Borderline case.** The 2018 OpenADx entry has 752 whitespace-separated tokens and 749 words by the method above. I left it out of the 25. [OpenADx schedule entry](https://archive.fosdem.org/2018/schedule/event/automated_driving/)

### Entries over 750 in the 2022–2026 schedules

These entries answer the archive-wide length question. Their conference dates fall after the bounty cutoff. Independent earlier publication of the exact words would need separate evidence. The 2026 “Lightning Talks” entry groups several talks on one page.

| Edition | Schedule entry | Abstract | Description | Total |
|---|---|---:|---:|---:|
| 2022 | [Fuzion Language Update](https://archive.fosdem.org/2022/schedule/event/fuzionlang/) | 139 | 3071 | **3,210** |
| 2022 | [Designing a new Language for Safety: Fuzion](https://archive.fosdem.org/2022/schedule/event/safety_designing_a_new_language_for_safety_fuzion/) | 220 | 2371 | **2,591** |
| 2022 | [Fuzion: A New Language For The OpenJDK Unifying Java's Concepts](https://archive.fosdem.org/2022/schedule/event/fuzion/) | 107 | 2367 | **2,474** |
| 2023 | [Fuzion — Intro for Java Developers: Mapping Java's Features to Simpler Mechanisms](https://archive.fosdem.org/2023/schedule/event/fuzion/) | 119 | 1397 | **1,516** |
| 2023 | [Algebraic Effects and Types as First-Class Features in the Fuzion Language](https://archive.fosdem.org/2023/schedule/event/fuzionlang/) | 198 | 1183 | **1,381** |
| 2023 | [IDP-Z3, a reasoning engine for FO(.)](https://archive.fosdem.org/2023/schedule/event/idpz3/) | 128 | 829 | **957** |
| 2023 | [FOSSbot: An open source and open design educational robot](https://archive.fosdem.org/2023/schedule/event/fossbot/) | 221 | 709 | **930** |
| 2025 | [Effects Everywhere: Error Handling and Design-By-Contract in Fuzion](https://archive.fosdem.org/2025/schedule/event/fosdem-2025-5696-effects-everywhere-error-handling-and-design-by-contract-in-fuzion/) | 1499 | — | **1,499** |
| 2026 | [FOSS in times of war, scarcity and (adversarial) AI](https://archive.fosdem.org/2026/schedule/event/FE7ULY-foss-in-times-of-war-scarcity-and-ai/) | 1104 | — | **1,104** |
| 2026 | [Lightning Talks](https://archive.fosdem.org/2026/schedule/event/9JQJ9M-bioinformatics_lighthning_talks/) | 972 | — | **972** |

## Local detector comparison

**Question.** Can a local score help select a 750-word historical passage that commercial Pangram 4.1 will flag? The relevant evidence is whether the same human passages are flagged by both systems. Accuracy on modern AI writing answers a different question. I reviewed public model cards, papers and benchmarks available on 1 December 2026. Three models were also run locally on this search's passages.

### Published comparisons against Pangram

| Comparison | Result |
|---|---|
| Open Pangram Llama vs. commercial Pangram 4, same historical web pages | Among 20,100 pages, the open model flagged 1,593 and the commercial model flagged two. The sets had zero pages in common. Inputs were capped at 750 words, and the study identifies the commercial version as 4. With only two commercial flags, this cannot establish a general recall rate. [Study §4.2.3](https://arxiv.org/html/2610.36631v1#S4.SS2.SSS3) |
| English archival search using a local detector, followed by checks on 4.1 | A researcher ranked 273,122 old passages and tested ten highly ranked selections of about 780 words. Pangram returned human on all ten. The same researcher found that EditLens, Desklib and a ModernBERT-based checker favored a set of 297 difficult passages already called human by 4.1. The ten outcomes are a small sample. [Researcher's results](https://huggingface.co/lhallee/ai-vs-human-checker) |
| Attempt to predict commercial Pangram scores in Spanish fiction | In a November 2026 working paper, a word-and-character classifier achieved 0.955 AUC on unseen generators. Its rank correlation with Pangram was 0.21 across 19 measured passages. On a separate controlled set of 132 measurements, passage-level correlation reached 0.74, yet the classifier also flagged 45% of unseen handwritten fiction. The paper does not establish performance on 750-word pre-2022 4.1 positives. [Busom, working paper](https://www.academia.edu/182125857/Pre_Registered_Negative_Results_on_Predicting_a_Commercial_AI_Text_Detector_and_Fingerprinting_an_Author_in_Spanish_Literary_Prose) |

### Other local options reviewed

| Model or toolkit | Result that bears on the choice |
|---|---|
| Open Pangram EditLens, Llama 3.2 3B and RoBERTa-large | On Pangram's 10,000-text RAID sample, Llama had macro-F1 0.930, flagged 0.3% of human texts and missed 6.2% of AI texts. RoBERTa had macro-F1 0.736, flagged 0.7% of human texts and missed 28.8% of AI texts. Their input limits are 1,024 and 512 tokens respectively. Pangram released both under CC BY-NC-SA 4.0. [Official comparison](https://www.pangram.com/blog/introducing-open-pangram) |
| Ouroboros v7 | Independent implementation of the published Pangram 4 method. It returns human, assisted and generated spans. Its English and French evaluation reported 98.9% detection at 1% false positives on the developer's in-distribution test. The developer used different training data and a different backbone from Pangram. The weights are 3.4 GB and Apache-2.0. [Model card](https://huggingface.co/Jour/ouroboros-detector) |
| MELD | The researchers report 99.7% detection at a 1% false-positive rate on MELD-eval, and 98% on a generator from a family absent from training. These numbers measure detection of AI output. [Original paper](https://arxiv.org/abs/2605.06903) |
| Mesmer 4B and 9B | English models with sentence-level outputs. The developer reports that the 9B model missed 24 of 594 AI style imitations and flagged three of 495 human texts on the Epoch comparison. Their table gives 17 misses and zero human flags for Pangram 4. The 9B 8-bit weights are about 8 GB. The card specifies noncommercial terms. [Model card and evaluation protocol](https://huggingface.co/mesmertech/mesmer-ai-detector-9b) |
| SlopTotal, including SuperAnnotate, Desklib, Fakespot and ReMoDetect | A self-hosted CPU toolkit with 23 engines and about 9 GB of weights. Its SlopBench study compared 1,626 human texts with 1,626 matched AI texts. Overall English ranking AUC was 0.939 for SuperAnnotate, 0.936 for Desklib, 0.917 for Fakespot and 0.866 for ReMoDetect. At the individual engines' 0.5 cutoff, they flagged 16.5%, 13.6%, 23.7% and 25.2% of human texts respectively. These rates use the raw engines, before the toolkit combines them. [Matched benchmark](https://sloptotal.com/research/slopbench-2026-detectors-vs-models/) · [All 23 engines](https://sloptotal.com/engines/) · [Local setup](https://sloptotal.com/self-host/) |
| GPTTrace v8s, DeBERTa-ConPara and ModernBERT classifiers | GPTTrace publishes 4-bit ONNX for CPU and reports 2.3% flags on its old web copy at its raw cutoff. DeBERTa-ConPara reports 96.57% AI detection on the hidden RAID test at 1% false positives. Raschka also releases a ModernBERT classifier and eight companion classifiers. These are options for measuring general English authorship signals. [GPTTrace](https://huggingface.co/nakas/gpttrace-v8s-1b) · [ConPara paper](https://aclanthology.org/2026.aacl-long.82/) · [ModernBERT model collection](https://huggingface.co/rasbt/ai-text-detector-modernbert) |
| Open Text Detector, GigaCheck, DetectorScope and Linda | Open Text Detector scores research papers at document, sentence and token level. GigaCheck locates generated spans. DetectorScope identifies which learned features contributed to its own prediction. Linda has local English, Polish and Russian modes. These systems can help inspect why a local model found a passage unusual. [Open Text Detector](https://github.com/woog97/open-text-detector) · [GigaCheck](https://aclanthology.org/2026.findings-acl.213/) · [DetectorScope](https://github.com/google-deepmind/detectorscope) · [Linda](https://github.com/Lendarixon/Linda) |
| Tokenizer statistics, including Binoculars, Fast-DetectGPT and log-rank | Implementations and the scoring language model matter. In SlopBench's small-model implementations, GPT-2 perplexity ranked at 0.644 AUC and Fast-DetectGPT at 0.632. In the separate historical crawl study, false positives of the full Falcon Binoculars and Open Pangram were effectively uncorrelated on 1.77 million English control pages. [Engine implementations](https://sloptotal.com/engines/) · [Historical crawl, Appendix B.1](https://arxiv.org/html/2610.36631v1#A2.SS1) |
| Portuguese and Hindi | Detecting-ai publishes a Portuguese BERT model under CC BY-NC 4.0. Its authors report about 0.99 macro-F1 on their test set. MULTITuDE is a separate benchmark that includes Portuguese among 11 languages. For Hindi, IndicDetect reports a generalization score of 85.17 for fine-tuned XLM-R-Large, 58.07 for Fast-DetectGPT and 54.60 for Binoculars. This is mean macro-F1 on a 0–100 scale across its domain, generator and perturbation tests. Neither benchmark establishes agreement with 4.1 on old Portuguese or Hindi prose. [Portuguese model](https://huggingface.co/Detecting-ai/pt-ai-detector) · [MULTITuDE](https://aclanthology.org/2023.emnlp-main.616/) · [IndicDetect evaluation](https://github.com/dbhaskarganesh/IndicDetect) |

### Local test on the actual passages

I ran Desklib v1.01, Fakespot RoBERTa and Tamarillo Tiny v2 on CPU. Inputs were all 25 historical FOSDEM entries from the table above, the exact 775-word Urbit description as a separate check, and 16 distinct English passages of at least 750 whitespace-counted words with saved 100% human Pangram 4.1 reports. I matched the control text bytes to the SHA-256 in the original evidence log. The 16 were selected from available hash-matched English files. They are a convenience sample. None supplies a 4.1-positive example, so these results cannot estimate how many real bounty candidates a local filter would discard.

Every model saw the same text boundaries. I split a passage at its middle word boundary whenever it exceeded 512 tokens for any of the three tokenizers, repeating until every chunk fit all three. No words were dropped. For each model I counted the words in chunks with local AI score ≥0.50 and divided by the total word count. The percentages below are this local measurement. Commercial 4.1 uses its own segmentation and separate AI-generated and AI-assisted labels. A 75% cutoff here is an illustrative decision rule. No paid scans were run.

I used the official Tamarillo FP16 ONNX checkpoint and publicly available ONNX exports of the other two, including a quantized Desklib export. Results can vary with checkpoint, precision, segmentation and threshold. Pinned files: [Desklib export](https://huggingface.co/ns1703/desklib-ai-text-detector-onnx/tree/c70d913faedf75bd47f0dca342f43f1165ee9595) · [Fakespot export](https://huggingface.co/Lynote/fakespot-ai-roberta-base-ai-text-detection-v1-browser/tree/75d794c69eecf566e98aa7717327aed159f21f21) · [Tamarillo export](https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en/tree/8d8113c4f95f37bc90dbfffab564bba2fc1ed5d4).

**Observed outcome.** On the exact 775-word Urbit description, Fakespot flagged both chunks (387 and 388 words), while Desklib and Tamarillo flagged neither. On the archived child-friendly edition of the Convention on the Rights of the Child, every local detector flagged chunks covering at least 75% of the words, and the saved 4.1 result was 100% human. Of the 25 full FOSDEM entries, only Fakespot reached the local 75% cutoff, on ERASER and the distributed enclave framework talk. The other models never reached it on those 25 entries. Apply the cutoff to unrounded values. [Private 4.1 control report](https://www.pangram.com/history?id=46abc788-065c-4a08-a376-d79186ea556f&resultType=text)

| Local outcome | Desklib | Fakespot | Tamarillo |
|---|---:|---:|---:|
| Known 4.1-human controls with any locally flagged chunk | 8 / 16 | 12 / 16 | 7 / 16 |
| Known 4.1-human controls with ≥75% of words in flagged chunks | 3 / 16 | 3 / 16 | 1 / 16 |
| FOSDEM entries with ≥75% of words in flagged chunks | 0 / 25 | 2 / 25 | 0 / 25 |

#### Verified Urbit description

| Passage | Chunks | Desklib | Fakespot | Tamarillo |
|---|---:|---:|---:|---:|
| [Urbit, verified 775-word description](https://archive.fosdem.org/2018/schedule/event/urbit/) | 2 | 0% | 100% | 0% |

#### All 25 FOSDEM schedule entries

| Passage | Chunks | Desklib | Fakespot | Tamarillo |
|---|---:|---:|---:|---:|
| [A tool for Community Supported Agriculture (CSA) management, OpenOlitor](https://archive.fosdem.org/2020/schedule/event/openolitor_community_supported_agriculture/) | 4 | 0% | 24.95% | 0% |
| [An Open-Source Framework for Developing Heterogeneous Distributed Enclave Applications](https://archive.fosdem.org/2021/schedule/event/tee_sancus/) | 4 | 25.00% | 75.00% | 50.00% |
| [CoffeeBeam](https://archive.fosdem.org/2020/schedule/event/beam_coffeebeam_beam_vm_android/) | 3 | 0% | 49.94% | 0% |
| [EESSI: One Scientific Software Stack to Rule Them All](https://archive.fosdem.org/2021/schedule/event/eessi/) | 4 | 50.00% | 74.94% | 24.94% |
| [ERASER: Early-stage Reliability And Security Estimation for RISC-V](https://archive.fosdem.org/2020/schedule/event/riscv_eraser/) | 4 | 0% | 75.00% | 0% |
| [From TRL to MRL: Assessing Open Source Project Market Readiness](https://archive.fosdem.org/2017/schedule/event/open_source_market_readiness/) | 2 | 0% | 49.93% | 0% |
| [GPU-Enabled Polyphase Filterbanks](https://archive.fosdem.org/2017/schedule/event/gpupfb/) | 4 | 0% | 25.03% | 0% |
| [Heads OEM device ownership/reownership : A tamper evident approach to remote integrity attestation](https://archive.fosdem.org/2020/schedule/event/firmware_hodorateatria/) | 4 | 0% | 25.03% | 0% |
| [HPVM: Extending LLVM For Compiling to Heterogeneous Parallel Systems](https://archive.fosdem.org/2020/schedule/event/llvm_hpvm/) | 4 | 0% | 74.94% | 50.00% |
| [Next Generation Internet Initiative](https://archive.fosdem.org/2018/schedule/event/next_generation_internet/) | 3 | 0% | 0% | 0% |
| [Open ESP](https://archive.fosdem.org/2020/schedule/event/riscv_openesp/) | 4 | 25.00% | 50.00% | 0% |
| [Open source home automation](https://archive.fosdem.org/2015/schedule/event/home_automation/) | 2 | 49.94% | 49.94% | 49.94% |
| [Peer to Peer Realtime with Blockchains](https://archive.fosdem.org/2016/schedule/event/blockchains/) | 4 | 0% | 0% | 0% |
| [PicoTCP on Mobile Ad Hoc networks](https://archive.fosdem.org/2015/schedule/event/picotcp_networks/) | 4 | 0% | 0% | 0% |
| [Preserving numerical algorithms](https://archive.fosdem.org/2019/schedule/event/retro_preserving_algorithms/) | 4 | 0% | 49.95% | 0% |
| [RedWax - trust only yourself](https://archive.fosdem.org/2020/schedule/event/redwax_trust_only_yourself/) | 3 | 0% | 0% | 0% |
| [Reimagining EDSAC in open source](https://archive.fosdem.org/2018/schedule/event/edsac/) | 2 | 0% | 50.00% | 0% |
| [Reverse-engineering as a crossroads for investigation, science and open tools and technologies](https://archive.fosdem.org/2021/schedule/event/open_research_reverse_engineering/) | 4 | 0% | 0% | 24.95% |
| [RFC 1984](https://archive.fosdem.org/2020/schedule/event/dip_rfc1984/) | 4 | 0% | 49.96% | 0% |
| [Rustifying the Virtual Machine Introspection ecosystem](https://archive.fosdem.org/2020/schedule/event/rust_vm_introspection/) | 4 | 0% | 0% | 0% |
| [Rusty instruments](https://archive.fosdem.org/2020/schedule/event/rust_muses/) | 3 | 0% | 49.94% | 49.94% |
| [The Fuzion Language](https://archive.fosdem.org/2021/schedule/event/fuzionlang/) | 13 | 12.49% | 49.95% | 43.72% |
| [Urbit: the personal server](https://archive.fosdem.org/2018/schedule/event/urbit/) | 4 | 25.00% | 0% | 0% |
| [Webpush notifications for Kinto](https://archive.fosdem.org/2017/schedule/event/python_kinto/) | 4 | 0% | 0% | 0% |
| [Yocto and IoT - a retrospective](https://archive.fosdem.org/2016/schedule/event/iotyocto/) | 4 | 0% | 0% | 0% |

#### Historical controls with private 4.1 reports

| Passage | Chunks | Desklib | Fakespot | Tamarillo |
|---|---:|---:|---:|---:|
| [A. M. Turing, Computing Machinery and Intelligence, 1950](https://www.pangram.com/history?id=a6ac4281-734c-4528-b568-c5b42a9f6a58&resultType=text) | 3 | 0% | 49.94% | 0% |
| [Christopher Smart, Jubilate Agno, cat Jeoffry fragment, published 1939](https://www.pangram.com/history?id=944d09bf-36e9-4591-9d71-673aee407cf6&resultType=text) | 4 | 0% | 0% | 0% |
| [College Board, 2019 AP Seminar individual written argument, sample A, sustainable agriculture in China](https://www.pangram.com/history?id=5c8efd90-460d-4a99-8020-5465f881b6bc&resultType=text) | 4 | 25.02% | 74.98% | 0% |
| [College Board, 2019 AP Seminar individual written argument, sample B, climate change](https://www.pangram.com/history?id=3b34fcd0-2e76-4e66-96f8-eab57b22089b&resultType=text) | 4 | 100% | 0% | 0% |
| [College Board, 2019 AP Seminar individual written argument, sample C, technological advancement and conservation](https://www.pangram.com/history?id=be3bdcfd-ca9d-4bf0-9442-7b4cae0d9acf&resultType=text) | 4 | 0% | 0% | 0% |
| [Convention on the Rights of the Child, 1989, official English](https://www.pangram.com/history?id=8ce2e32e-ffef-4baa-b1e0-77dd70b0a72b&resultType=text) | 8 | 87.48% | 62.48% | 37.52% |
| [Convention on the Rights of the Child, 2019 child-friendly English edition](https://www.pangram.com/history?id=46abc788-065c-4a08-a376-d79186ea556f&resultType=text) | 3 | 75.00% | 75.00% | 100% |
| [David Chalmers, Facing Up to the Problem of Consciousness, 1995](https://www.pangram.com/history?id=5e4546bc-935d-4594-aab5-ba033642e86f&resultType=text) | 4 | 24.93% | 74.98% | 24.93% |
| [David Chalmers, Hard and Easy Problems, 2005 archived annotated bibliography](https://www.pangram.com/history?id=4cfeb5f3-334b-4d33-bf77-f1079d0cb9b7&resultType=text) | 4 | 0% | 49.95% | 49.95% |
| [David Chalmers, Subjectivity and Objectivity, 2005 archived annotated bibliography](https://www.pangram.com/history?id=34d7f983-eb15-4644-8ce6-2316ef7549d0&resultType=text) | 8 | 0% | 0% | 0% |
| [Ecclesiastes, Bible in Basic English, 1949 complete translation](https://www.pangram.com/history?id=e2d5197b-7817-4a0a-aa2e-cd62b462edc2&resultType=text) | 2 | 0% | 50.00% | 50.00% |
| [John Searle, Minds, Brains, and Programs, 1980](https://www.pangram.com/history?id=4c1134f1-1481-4e8e-a2a9-1df8bd045be6&resultType=text) | 4 | 0% | 24.97% | 0% |
| [Tao Lin, Drive, Bear Parade, August 2006](https://www.pangram.com/history?id=6b4ebcd5-3e61-465e-9c08-977290a16d5a&resultType=text) | 6 | 12.54% | 49.93% | 0% |
| [Tao Lin, Driveway, Bear Parade, August 2006](https://www.pangram.com/history?id=117e7b05-d4ea-41be-a73b-8402d5788002&resultType=text) | 4 | 0% | 100% | 0% |
| [Tao Lin, Richie, Bear Parade, August 2006](https://www.pangram.com/history?id=59553ef4-782d-449d-a4fa-835bbf3ef530&resultType=text) | 8 | 12.52% | 75.07% | 12.52% |
| [U.S. Securities and Exchange Commission, A Plain English Handbook, 1998](https://www.pangram.com/history?id=04f6e501-fd51-4e67-80ea-0ad89f6b973e&resultType=text) | 3 | 49.94% | 49.94% | 49.94% |

## Turkish candidates tested locally on 2 December 2026

The official 4.1 card lists a **0.0026%** false-positive rate for Turkish, counting any mixed label. It gives no passage identifiers or percentages for individual Turkish results. I found no public 4.1 report for the three exact passages below. This round used zero Pangram credits. [4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)

I ran the Turkish–English XLM-R detector from ertoluk on CPU, offline. I used the smallest number of approximately equal, consecutive word chunks for which every chunk fit the publisher’s 256-token inference example. Each chunk contained at least 60 whitespace-delimited words. Once the model had scored every chunk, I calculated the fraction of total words in chunks above its strict AI cutoff of 0.950. Scores below 0.480 fall in its human band. Intermediate scores are uncertain. This detector has no separate AI-assisted label. None of these local results measures 4.1 coverage. [Pinned model and thresholds](https://huggingface.co/ertoluk/ai-metin-dedektor/tree/2df7f6df282445a42353bb87fb512c4cb7c06fb5)

The first word count includes only whitespace-delimited tokens containing at least one letter. The second includes every whitespace-delimited token. The gzip ratio uses Python 3.15.2 defaults on UTF-8 bytes with no trailing newline. The SHA-256 identifies those same bytes.

**Şebnem Özdemir and Dilara Nergishan Koçer, *21. Yüzyılda Türkiye’nin Bilim İletişimi Uygulamaları Üzerine Bir Çalışma* (28 April 2020).** Printed pp. 376–378 (PDF pp. 4–6). Start with the paragraph beginning “Burns v.d. (2003:183)” under *Bilim İletişimi*. Include the following heading *Bilim Üretimi/Üreticileri* and its two paragraphs. Stop immediately before *Bilimsel Bilginin Toplum İçin Önemi*. [Original PDF, starting page](https://dergipark.org.tr/tr/download/article-file/1083532#page=4) · [Publisher](https://dergipark.org.tr/tr/pub/cbayarsos/article/685206) · [Crossref record](https://api.crossref.org/works/10.18026/cbayarsos.685206)

- The passage contains 769 tokens with letters and 796 whitespace-delimited tokens. The gzip ratio is 0.4076. SHA-256 `d12a33148f51648510b217c7e619d20a16f1c91f477e811e555b8eab5f3a652c`.
- Local classifications were 7 AI, 0 uncertain, 0 human. Those AI-flagged chunks contained 796 of the 796 words (100.0%). With eight shorter chunks over identical bytes, 8/8 exceeded 0.950. The DOI was registered on 27 April 2020. The issue shows publication on 28 April 2020, and the PDF metadata dates its creation and modification to 27 April. I found no separate pre-2022 Wayback capture of this PDF. Publisher PDF SHA-256 `9ecffac39be4755c6c41dc50d9e4810a32930780b6e91c8cf025e5af10b68079`.

**Turkish Constitutional Court, *Wikimedia Foundation Inc. ve diğerleri*, application 2017/22355 (26 December 2019).** Use the majority judgment, numbered paragraphs 85–93 inclusive, starting “85. URL adreslerinde” and ending “kararlarında gözetmemişlerdir.” The two Wayback captures yield identical passage bytes after whitespace normalization. [October 2020 capture](https://web.archive.org/web/20201024225009/https://kararlarbilgibankasi.anayasa.gov.tr/BB/2017/22355) · [January 2021 capture](https://web.archive.org/web/20210127191244/https://kararlarbilgibankasi.anayasa.gov.tr/BB/2017/22355) · [Official Gazette, 15 January 2020](https://www.resmigazete.gov.tr/eskiler/2020/01/20200115.pdf)

- The passage contains 770 tokens with letters and 795 whitespace-delimited tokens. The gzip ratio is 0.3905. SHA-256 `df3cbdd63060ced0214d51abcf780c04ab9eeca2b20896dd9eef1f88631f7070`.
- Local classifications were 5 AI, 1 uncertain, 1 human. Those AI-flagged chunks contained 568 of the 795 words (71.4%).

**Barış Özcan, *2017’de Zinciri Kırma* (25 December 2016).** Use the 30 consecutive body paragraphs between the two 2018 calendar promotions in the 2021 capture. Start “O gün 2016 için” and end “Sonsuzluğa biraz daha yaklaşmak için…”. The current page contains typography changes. The counts and hash use the archive. [October 2021 capture](https://web.archive.org/web/20211026110055/https://barisozcan.com/2017de-zinciri-kirma/) · [Current author page](https://barisozcan.com/yazi/2017de-zinciri-kirma/)

- The passage contains 759 tokens with letters and 777 whitespace-delimited tokens. The gzip ratio is 0.4405. SHA-256 `f5a4d2702ff82229883fc53020be3830cb2f740a8604d827b271cd65e993c15d`.
- Local classifications were 1 AI, 0 uncertain, 5 human. Those AI-flagged chunks contained 130 of the 777 words (16.7%).

For reproducing the input, omit page furniture, join wrapped lines inside a paragraph with a space, and separate paragraphs and internal headings with two LF characters. Keep the printed words, punctuation and inline citations. For the court decision, keep the paragraph numbers. For the Özcan piece, use the historical HTML.

## Long Turkish poetry tested locally on 2 December 2026

**318 distinct passages from 65 Turkish-language poetry records were scored offline with two detectors. None reached 75% on both.** One passage reached 75% on XLM-R alone and fell to 55.60% when the same text was split into nine chunks. No Pangram check was run and this round cost zero credits. The referenced file `Turkish-poetry-local-results.csv` was missing from the archive.

### Two passages from Nâzım Hikmet’s *Kuvâyi Milliye*

Both appear in the same public transcription committed on 12 October 2021. Yapı Kredi also identifies the author and lists a January 2002 edition. The word numbers below start at the first verse after the contents and opening headings. The last two columns repeat both detectors on the identical 750 words, changing only the chunk boundaries. [2021 source, JSON record 1934 counting from zero](https://github.com/Mrjavaci/Turkish-Poems/blob/0e95baaef78388fc40c033645c77adde051394cc/PoemsJson.json) · [Publisher’s edition](https://www.yapikrediyayinlari.com.tr/siirler-3-kuvayi-milliye.aspx)

| Inclusive poem words | gzip ratio | Initial XLM-R | Initial BERTurk | Nine chunks, XLM-R | Nine chunks, BERTurk |
|---|---:|---:|---:|---:|---:|
| 2,251–3,000 | 0.4930020 | 563/750 (75.07%) | 0/750 (0%) | 417/750 (55.60%) | 0/750 (0%) |
| 3,626–4,375 | 0.5065523 | 535/750 (71.33%) | 107/750 (14.27%) | 499/750 (66.53%) | 83/750 (11.07%) |

The first result cleared 75% by one word. Its initial split had eight chunks, six of which XLM-R flagged. BERTurk’s highest AI probability across those eight chunks was below 0.002. The second passage had the strongest agreement in the batch, with both models flagging the same 107 words. Across all poems, the largest fraction BERTurk flagged in any one passage was 14.40%, in Murathan Mungan’s *Yalnız Bir Opera*. Neither detector flagged any chunk in 250 of the 318 passages.

To reproduce the two exact passages, download the pinned JSON linked above as `PoemsJson.json`. These offsets count Unicode characters after HTML entities are decoded and outer whitespace is stripped. The checksums cover UTF-8 bytes with the original interior line breaks and no added trailing newline.

```python
import hashlib
import html
import json
from pathlib import Path

entry = json.loads(Path("PoemsJson.json").read_text(encoding="utf-8"))[1934]
body = html.unescape("\n".join(entry["icerik"])).strip()
for start, stop, expected in [
    (16589, 22369, "dfc7aab8196c4ebeda5e83c0f0ce7305e740db42824ce8ab132554f151a439c0"),
    (27018, 32552, "8e5fa002544f2e7571cb50a0c3d02a9a05d7f6e22f066629a2d452e2fa30fed9"),
]:
    passage = body[start:stop].encode("utf-8")
    assert hashlib.sha256(passage).hexdigest() == expected
    Path(f"kuvayi-milliye-{start}.txt").write_bytes(passage)
```

### Scope and interpretation

- I checked 33,973 records across five collections, removed duplicate or near-duplicate postings, and excluded identifiable essays, glossaries, translations and compilations during selection. The final set included named works and community verse. Twenty-four records lacked verified titles and appear under their source record numbers. The five collections have different coverage, so these results cannot estimate a false-positive rate for Turkish poetry overall. [Mrjavaci collection](https://github.com/Mrjavaci/Turkish-Poems/tree/0e95baaef78388fc40c033645c77adde051394cc) · [2013 collection](https://github.com/caliskanfurkan/siirler/tree/1ea05715843c430fa40e5fc5804ba92e632aa5e8) · [okg](https://huggingface.co/datasets/okg/turkish-poems/tree/9ad3dd427c226e588642000394eae8a394c4c845) · [emreokcular](https://www.kaggle.com/datasets/emreokcular/turkish-poems) · [bilalelebi](https://www.kaggle.com/datasets/bilalelebi/turkish-poems)
- Each passage contains exactly 750 whitespace-delimited tokens with at least one letter. I kept punctuation and original wording, decoded source markup and scored text from one record at a time. Windows start every 375 words, plus the final 750 words of each retained text. This produced 288 passages. I added 30 overlapping passages from *Kuvâyi Milliye* at 125-word intervals after seeing its initial results. The 318 passages cover 117,898 distinct word positions.
- **118 passages from 28 works have pre-2022 textual evidence.** Each came directly from a pinned 2013 or 2021 source, or all 750 consecutive words matched a June 2021 corpus after NFC and whitespace normalization. The other 200 passages have later source copies and their earlier wording remains unverified. Of all passages, 309 met the 0.25 gzip threshold, including all 118 with dated wording. The ratios use Python 3.15.2 on the exact scored passage bytes. [June 2021 corpus](https://github.com/SudeVural/Turkish-Poem-Generator/blob/945502192260d2a47cf9437a56f5069057a685c7/poem%20generator/all_poems.txt)
- I used the Turkish–English XLM-R detector’s strict AI cutoff of 0.950 and the standalone BERTurk cutoff of 0.462273 from its publisher’s configuration. Inference used full precision on CPU, the published BERTurk normalization, and identical chunk boundaries for both models. Each passage used at least seven balanced consecutive chunks, increasing the count until both tokenizers fit every chunk within 256 tokens without truncation. Four passages needed chunks below XLM-R’s recommended minimum of 60 words. All chunks in the two highlighted passages exceeded that minimum. [XLM-R model and limits](https://huggingface.co/ertoluk/ai-metin-dedektor/tree/2df7f6df282445a42353bb87fb512c4cb7c06fb5) · [BERTurk model](https://huggingface.co/ads2009/turkish-ai-text-detector-berturk-v2/tree/bc9df3aab4cb42cf8e6bea0a7fb377b12b8bb661) · [Published BERTurk threshold](https://huggingface.co/ads2009/sentinel-ai-tr-v2-ensemble/blob/dbf8a9679121c17361491ed63e0bd1dcb0be096c/ensemble_config.json) · [Published normalization](https://huggingface.co/spaces/ads2009/sentinel-ai/blob/0a73b5ed49006dc6961d1cf4ca161d54253dd663/backend.py)
- Percentages give the share of the 750 words belonging to chunks that a local model flagged. Each local model has human and AI classes. Pangram 4.1’s combined AI-generated and AI-assisted coverage remains unknown for every row. The CSV records each source and record identifier, passage offsets, UTF-8 SHA-256, chunk sizes, raw probabilities, compression ratio, and historical source where verified.

## Full evidence log

The JSON below is the original private scan ledger, embedded verbatim. It includes the earlier searches, scores from other versions, passage identifiers, balance observations and private report URLs. Some running balance figures record an earlier point in time. The last observed balance was 2,330. The FOSDEM length audit above is a later addition.

```json
{
  "source_study": "https://arxiv.org/abs/2609.40295",
  "historical_dataset": "https://huggingface.co/datasets/pangram/WildAI-monthly",
  "pre_2022_documents": 60000,
  "old_document_labels": {
    "Human": 59938,
    "Mixed": 25,
    "AI": 37
  },
  "rows_meeting_750_whitespace_words_and_0_75_old_combined_fraction": 3,
  "historical_threshold_rows": [
    {
      "url": "https://bestactivator.com/2021/09/the-lambrecht-auction-the-best-of-the-west/",
      "whitespace_words": 795,
      "old_combined_fraction": 1.0
    },
    {
      "url": "https://blog.mrgreen.com/ie/sportsbook/warrington-vs-frampton/",
      "whitespace_words": 823,
      "old_combined_fraction": 0.7976855337619781
    },
    {
      "url": "https://192studio.com/2021/09/how-cognitive-science-is-shaping-the-future-of-social-science/",
      "whitespace_words": 815,
      "old_combined_fraction": 1.0
    }
  ],
  "candidates": [
    {
      "source": "https://blog.mrgreen.com/ie/sportsbook/warrington-vs-frampton/",
      "archive": "https://web.archive.org/web/20190920201531/https://blog.mrgreen.com/ie/sportsbook/warrington-vs-frampton/",
      "dataset_row": "https://huggingface.co/datasets/pangram/WildAI-monthly/viewer/default/train?row=45971",
      "record_id": "<urn:uuid:b8b031e2-009a-41af-b2c1-7a3b1d01a101>",
      "crawl": "CC-MAIN-2021-43",
      "crawl_date": "2021-10-17T09:19:21Z",
      "archive_publication_credit": "Mr Green, no personal byline visible",
      "historical_scored_input": {
        "model": "3.3.2",
        "whitespace_words": 823,
        "fraction_ai": 0.42797285318374634,
        "fraction_assisted": 0.3697126805782318,
        "fraction_human": 0.20231445133686066
      },
      "archived_passage": {
        "first_words": "Josh Warrington’s set to stop the",
        "last_words": "take the IBF Featherweight Championship belt home.",
        "includes_all_intervening_headings": true,
        "whitespace_words": 807,
        "utf8_bytes": 5020,
        "python_3_15_2_gzip_bytes": 2229,
        "gzip_ratio": 0.44402390438247014,
        "sha256": "3eedf4b9ad07426f34d8c67fc988ad2d7526f413fa108512be6385bd34a6d84d",
        "serialization": "Visible paragraph and heading text, separated by two newlines, UTF-8 without a trailing newline."
      },
      "live_check": {
        "date": "2026-12-01",
        "model": "4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "credits": 9,
        "report": "https://www.pangram.com/history/3756b190-d5ab-49db-8697-ffd0c8ef331c"
      }
    },
    {
      "source": "https://outdoorshelp.com/what-is-walk-up-camping/",
      "archive": "https://web.archive.org/web/20210801081920/https://outdoorshelp.com/what-is-walk-up-camping/",
      "dataset_row": "https://huggingface.co/datasets/pangram/WildAI-monthly/viewer/default/train?row=36438",
      "record_id": "<urn:uuid:335e6bd8-839d-497f-a2dd-43c001134b6d>",
      "crawl": "CC-MAIN-2021-31",
      "crawl_date": "2021-08-01T08:19:20Z",
      "archive_publication_credit": "Daleria Kristy",
      "historical_scored_input": {
        "model": "3.3.2",
        "whitespace_words": 1197,
        "fraction_ai": 0.6573740839958191,
        "fraction_assisted": 0.0,
        "fraction_human": 0.3426258862018585
      },
      "archived_passage": {
        "first_words": "Walk-up camping is a type of",
        "last_words": "able to use after they leave Yosemite.",
        "includes_all_intervening_headings": true,
        "whitespace_words": 878,
        "utf8_bytes": 4917,
        "python_3_15_2_gzip_bytes": 2172,
        "gzip_ratio": 0.4417327638804149,
        "sha256": "7940392a3a406405fecfae8f056a8fdae598d81a4fb2137c5e79323b99aa559e",
        "serialization": "Visible paragraph and heading text, separated by two newlines, UTF-8 without a trailing newline."
      },
      "live_check": {
        "date": "2026-12-01",
        "model": "4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "credits": 9,
        "report": "https://www.pangram.com/history/8238ccb2-dbf5-4a2d-9f54-70561c19fa2e"
      }
    },
    {
      "source": "https://demotix.com/types-of-car-wraps/",
      "archive": "https://web.archive.org/web/20220123091050/https://demotix.com/types-of-car-wraps/",
      "byline": "Tracy Finke",
      "publisher_publication_date": "2021-12-08",
      "earliest_archive_located": "2022-01-23",
      "dataset_row": "https://huggingface.co/datasets/pangram/WildAI-monthly/viewer/default/train?row=60668",
      "record_id": "<urn:uuid:afd0f6c2-9a35-4030-9d82-c989f519c811>",
      "crawl_date": "2022-01-23T09:10:50Z",
      "historical_scored_input": {
        "model": "3.3.2",
        "whitespace_words": 1134,
        "fraction_ai": 1.0,
        "fraction_assisted": 0.0
      },
      "archived_passage": {
        "whitespace_words": 834,
        "gzip_ratio": 0.37222946544980445,
        "sha256": "da3a15efc2d961a43decd9116b45bc1b39118cc7ef35b8b414a0ad3481df12a7",
        "passage": "Opening through the paragraph before How to Install a Car Wrap. Text matched the earliest located archive and current article, including headings, list items and in-sequence photo credits."
      },
      "live_check": {
        "date": "2026-12-01",
        "model": "4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "credits": 9,
        "report": "https://www.pangram.com/history/1f88746d-6d73-4ff5-bcf0-cf4109ad30c9"
      }
    }
  ],
  "historical_book_passages": [
    {
      "id": "aquinas-1066",
      "source": "https://isidore.co/aquinas/english/Ethics5.htm",
      "title": "Aquinas, Commentary on the Nicomachean Ethics, trans. C. I. Litzinger",
      "boundaries": "Book V, §§1066–1073 inclusive",
      "whitespace_words": 794,
      "utf8_bytes": 4457,
      "gzip_ratio": 0.4137312093336325,
      "sha256": "08f295902ae49b47d72a7d7523eaad77be964e380b058bf5f53c78e7b50fb489",
      "first_words": "1066. Then [2], at “If the first proposal,”",
      "last_words": "injustice, so too does he who distributes unjustly.",
      "live_check": {
        "date": "2026-12-01",
        "model": "4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history/1114c087-3797-417f-af1d-aadfa12b7933"
      }
    },
    {
      "id": "aquinas-1078",
      "source": "https://isidore.co/aquinas/english/Ethics5.htm",
      "title": "Aquinas, Commentary on the Nicomachean Ethics, trans. C. I. Litzinger",
      "boundaries": "Book V, §§1078–1082 inclusive",
      "whitespace_words": 803,
      "utf8_bytes": 4416,
      "gzip_ratio": 0.389945652173913,
      "sha256": "833fcaf9e564f4eea75cee9168cd9ee6cee262a3f2845849b70af2ae20cd6649",
      "first_words": "1078. After the Philosopher has finished the consideration",
      "last_words": "justice from which legal justice has its origin.",
      "live_check": {
        "date": "2026-12-01",
        "model": "4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history/ee2466fc-de15-44ac-9277-40ff4175699a"
      }
    },
    {
      "id": "hugo",
      "source": "https://www.gutenberg.org/files/29844/29844-h/29844-h.htm",
      "title": "Victor Hugo, Les Contemplations",
      "boundaries": "Book IV, start of XIV into XV, ending on a complete stanza, includes date and headings",
      "whitespace_words": 777,
      "utf8_bytes": 4446,
      "gzip_ratio": 0.48380566801619435,
      "sha256": "dcf1a1911d8baebb58b300e9d40ab242ebb4aaf72b7eef8b8bae6766ba520733",
      "first_words": "Demain, dès l'aube, à l'heure où blanchit la",
      "last_words": "doux comme une femme Je viens vous adorer!",
      "live_check": {
        "date": "2026-12-01",
        "model": "4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history/94ab9334-230c-4ab5-b3d2-40ec6c86322a"
      }
    },
    {
      "id": "stein",
      "source": "https://en.wikisource.org/wiki/Tender_buttons",
      "title": "Gertrude Stein, Tender Buttons (1914)",
      "boundaries": "Rooms, opening 16 complete paragraphs",
      "whitespace_words": 773,
      "utf8_bytes": 4027,
      "gzip_ratio": 0.41693568413210824,
      "sha256": "fa06ca2983c3c8943e8a856c3b3f2442a706fc7ac94f0998d324f946c7ffa630",
      "first_words": "Act so that there is no use in",
      "last_words": "would be if there had been no change.",
      "live_check": {
        "date": "2026-12-01",
        "model": "4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history/3590c37b-8dfa-464a-8428-c7da0b985f74"
      }
    },
    {
      "id": "glasse",
      "source": "https://en.wikisource.org/wiki/The_Art_of_Cookery_Made_Plain_and_Easy_%281774%29/Chapter_8",
      "title": "Hannah Glasse, The Art of Cookery Made Plain and Easy (1774 edition)",
      "boundaries": "Chapter VIII, from Yorkshire Christmas pie, includes intervening recipe headings",
      "whitespace_words": 845,
      "utf8_bytes": 4137,
      "gzip_ratio": 0.4176939811457578,
      "sha256": "40c7aa6756bbd24155d6db7c2b20488fa3d4c635e61624faf24f04917d52deb0",
      "first_words": "To make a Yorkshire Christmas pie. FIRST make",
      "last_words": "and made as above with the mutton fat.",
      "live_check": {
        "date": "2026-12-01",
        "model": "4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history/ee5ab52f-10a9-4224-9e2a-a8beecaaf629"
      }
    }
  ],
  "credit_balance_after_seven_checks": 2940,
  "paid_credits_used_after_seven_checks": 60,
  "external_checks": [
    {
      "source": "https://huggingface.co/datasets/woog/alphaxiv-pangram-results",
      "result": "99 original arXiv identifiers dated before 2022. All had zero AI-generated and zero assisted fractions. First-posting year does not establish version provenance."
    },
    {
      "source": "https://huggingface.co/datasets/vein05/gptzero-human-writing",
      "result": "20 GPTZero-selected examples cross-checked with Pangram 4.1. All had zero AI-generated and zero assisted fractions."
    },
    {
      "source": "https://avshah1.github.io/assets/pdf/papers/pro-se/Pro_Se_Automation.pdf#page=29",
      "result": "Figure 10 places the single 2019–2022 flagged complaint in 2022. None of the 600 documents from 2019–2021 was flagged."
    },
    {
      "source": "https://github.com/sagerock/ai-detector-test/blob/master/results.csv",
      "result": "50 historical court-opinion excerpts and 9 historical Wikipedia excerpts all labeled Human by Pangram 4.0."
    },
    {
      "source": "https://arxiv.org/html/2610.36631v1#S4.SS2.SSS3",
      "result": "Visokay et al. found two flags among 20,100 pages sampled from pre-2022 crawls, using Pangram 4 with inputs capped at 750 words. Identities, coverage and length of the two are unverified. Authors say scored page texts will be released upon publication."
    }
  ],
  "pango_lead": {
    "work": "Ô dieux",
    "author": "Philippe A. Pango",
    "edition": "2016, Leiden African Studies Centre acquisition recorded on 5 November 2018",
    "catalogue": "https://www.ascleiden.nl/content/new-acquisitions-week-44-2018",
    "isbn": "9782372230506",
    "leiden_catalogue_id": "9939324968802711",
    "archival_lead": "Author reports 66% AI-generated on longer material. Exact inputs, length, model version and original report not independently verified.",
    "author_interview": "https://pouvoirs-magazine.com/2026/10/08/philippe-pango-la-science-la-litterature-et-la-musique-nont-de-sens-que-si-elles-servent-a-inspirer/",
    "public_quotation": "https://abidjanmag.com/detecteur-dia-peut-il-se-tromper-laffaire-thelyson-orelien/",
    "diagnostic_only": {
      "whitespace_words": 76,
      "sha256": "d040128d99377ac9be96d3bd6e381618f2eeee4576ddf8004c3ef4a7050be0c5",
      "model": "4.1",
      "percent_ai": 0,
      "percent_assisted": 0,
      "percent_human": 100,
      "credits": 1,
      "report": "https://www.pangram.com/history/08501ab6-3ab6-409d-93d8-8b14d7b3737d"
    },
    "print_locator": {
      "evidence": "https://pouvoirs-magazine.com/2023/04/12/o-dieux-spiritualite-africaine-contre-religion-occidentale/",
      "note": "The 2023 review places the Vidor discussion on p. 40. The 2026 press quotation names Carter and Vidor. Page 40 is a starting point for a print lookup, not a confirmed match to the submitted passage."
    }
  },
  "current_credit_balance": 2330,
  "total_credits_spent": 670,
  "current_model_round_2026_12_01": {
    "start_balance": 2930,
    "end_balance": 2859,
    "credits_charged": 71,
    "checks": [
      {
        "id": "capek",
        "title": "Karel Čapek, R.U.R., Czech original",
        "source": "https://cs.wikisource.org/wiki/R.U.R./P%C5%99edehra",
        "bounds": "Opening of the prologue, including stage directions and speaker labels",
        "whitespace_words": 783,
        "words_with_letters": 778,
        "gzip_ratio": 0.48950239709042814,
        "sha256": "e88a0f2fc4024bf88cdfcfd8a40dd32b52558c31551d96e6d5370e4579fd9bad",
        "opening": "Ústřední kancelář továrny Rossum's Universal Robots. Vpravo vchod.",
        "closing": "jsme my. Slečno Gloryová, to byl ohromný okamžik.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=75c3c781-d1be-4a51-a340-57413afe070b&resultType=text"
      },
      {
        "id": "arany",
        "title": "János Arany, Toldi estéje, Hungarian original",
        "source": "https://www.mek.oszk.hu/00500/00597/html/te01.htm",
        "bounds": "First canto from first line through complete stanza. Intervening stanza numbers retained.",
        "whitespace_words": 819,
        "words_with_letters": 801,
        "gzip_ratio": 0.5363403944485026,
        "sha256": "bc8c5342dfead9c59e99315d09ae870d0cdb1dd7942525ba33e52426277fc38d",
        "opening": "Őszbe csavarodott a természet feje, Dérré vált a",
        "closing": "van, De ahol halott nincs, minek ásnak ottan?",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=b3b11f1f-9fa0-46b5-beba-1526f8727df5&resultType=text"
      },
      {
        "id": "zamenhof",
        "title": "L. L. Zamenhof, Fundamento de Esperanto, 1905",
        "source": "https://eo.wikisource.org/wiki/Fundamento_de_Esperanto/Anta%C5%ADparolo",
        "bounds": "Foreword from its first sentence through a paragraph ending",
        "whitespace_words": 875,
        "words_with_letters": 852,
        "gzip_ratio": 0.4038058991436727,
        "sha256": "99e067c35a03ed280dc4fe28f8e6445acca4b9e22eff978af2feaf1abe2aa531",
        "opening": "Por ke lingvo internacia povu bone kaj regule",
        "closing": "neniu havas la rajton fari ian ŝanĝon. »",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=120642ca-de98-4a97-a20f-56f6f374ad74&resultType=text"
      },
      {
        "id": "pessoa",
        "title": "Fernando Pessoa as Álvaro de Campos, Tabacaria",
        "source": "https://pt.wikisource.org/wiki/Tabacaria",
        "bounds": "Beginning of the Portuguese poem, in order",
        "whitespace_words": 888,
        "words_with_letters": 884,
        "gzip_ratio": 0.48263400923509336,
        "sha256": "959fb2cafb1b6d6f7cc440ad022f68b0a8a0bd05a20061b608a8c811d8a52398",
        "opening": "Não sou nada. Nunca serei nada. Não posso",
        "closing": "degredo, E tudo isto é estrangeiro, como tudo.)",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=9ecc311b-1fd7-47f1-8fa7-7368162ed8c7&resultType=text"
      },
      {
        "id": "searle",
        "title": "John Searle, Minds, Brains, and Programs, 1980",
        "source": "https://cse.buffalo.edu/~rapaport/Papers/Papers.by.Others/Searle/searle80.html",
        "bounds": "Paragraph introducing the Chinese-room thought experiment onward, through a paragraph ending",
        "whitespace_words": 917,
        "words_with_letters": 909,
        "gzip_ratio": 0.3714013346043851,
        "sha256": "81fec24449610a05f21f55bd001540f92f22da08d8102765d09bc70d34773f10",
        "opening": "One way to test any theory of the",
        "closing": "where they are also instantiations of a program.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=4c1134f1-1481-4e8e-a2a9-1df8bd045be6&resultType=text"
      },
      {
        "id": "turing",
        "title": "A. M. Turing, Computing Machinery and Intelligence, 1950",
        "source": "https://www.abelard.org/turpap/turpap.php",
        "bounds": "Section 6, from (4) The Argument from Consciousness, through a complete paragraph including intervening dialogue",
        "whitespace_words": 775,
        "words_with_letters": 772,
        "gzip_ratio": 0.46882849965745604,
        "sha256": "bb1c8f51c4272883061fc0eb97d700d936b2f5fecf6f1f291be3c1a8a5e014ae",
        "opening": "(4) The Argument from Consciousness This argument is",
        "closing": "special consideration as indicated by the page numbers.)",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=a6ac4281-734c-4528-b568-c5b42a9f6a58&resultType=text"
      },
      {
        "id": "smart",
        "title": "Christopher Smart, Jubilate Agno, cat Jeoffry fragment, published 1939",
        "source": "https://www.uwyo.edu/numimage/2430readings.htm",
        "bounds": "Entire continuous cat passage as printed on the university reading list",
        "whitespace_words": 853,
        "words_with_letters": 853,
        "gzip_ratio": 0.42962796952039445,
        "sha256": "c6c9edfeed5555ab53d8f5185aa7192bc91cc8bd02687a935e79a604af620fd3",
        "opening": "For I will consider my Cat Jeoffry. For",
        "closing": "can swim for life. For he can creep.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=944d09bf-36e9-4591-9d71-673aee407cf6&resultType=text"
      },
      {
        "id": "basic",
        "title": "Ecclesiastes, Bible in Basic English, 1949 complete translation",
        "source": "https://ebible.org/engBBE/ECC01.htm",
        "bounds": "Beginning of chapter 1 continuing through consecutive verses of chapter 2, verse numbers retained",
        "whitespace_words": 830,
        "words_with_letters": 791,
        "gzip_ratio": 0.41214859437751006,
        "sha256": "587c24b657e92b761bebfe4afcc18e4b775e902f8b52eaa363ef733c2f70542e",
        "opening": "1 The words of the Preacher, the son",
        "closing": "my heart: This again is to no purpose.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=e2d5197b-7817-4a0a-aa2e-cd62b462edc2&resultType=text"
      }
    ]
  },
  "human_revision_round_2026_12_01": {
    "start_balance": 2859,
    "end_balance": 2754,
    "credits_charged": 105,
    "child_friendly_version_provenance": "https://www.unicef.org/media/110081/file/UNICEF%20Child%20Rights%20Education%20with%20children%20aged%200-6%20years.pdf",
    "checks": [
      {
        "id": "crc",
        "title": "Convention on the Rights of the Child, 1989, official English",
        "source": "https://www.unicef.org/child-rights-convention/convention-text",
        "bounds": "Complete articles 1 through 20, including article headings and in-sequence explanatory notes. All four editions cover the same rights.",
        "whitespace_words": 2100,
        "words_with_letters": 2034,
        "gzip_ratio": 0.3209017959495606,
        "sha256": "199ea1f1e472e0fada6c289138a82f9d0b1f1e53e4b237999ac67adbdba6e7ed",
        "opening": "Article 1 For the purposes of the present",
        "closing": "the child's ethnic, religious, cultural and linguistic background.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=8ce2e32e-ffef-4baa-b1e0-77dd70b0a72b&resultType=text"
      },
      {
        "id": "crckids",
        "title": "Convention on the Rights of the Child, 2019 child-friendly English edition",
        "source": "https://www.unicef.org/child-rights-convention/convention-text-childrens-version",
        "bounds": "Complete articles 1 through 20, including article headings and in-sequence explanatory notes. All four editions cover the same rights.",
        "whitespace_words": 816,
        "words_with_letters": 792,
        "gzip_ratio": 0.3921971252566735,
        "sha256": "4d3615c5d7f1de0c2659f0e1d64d98a8252f5e1c96bc9654837702bf36c0221f",
        "opening": "1. Definition of a child A child is",
        "closing": "culture, language and other aspects of their life.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=46abc788-065c-4a08-a376-d79186ea556f&resultType=text"
      },
      {
        "id": "crccamara",
        "title": "Original Brazilian publication, Decree 99.710, 1990",
        "source": "https://www2.camara.leg.br/legin/fed/decret/1990/decreto-99710-21-novembro-1990-342735-publicacaooriginal-1-pe.html",
        "bounds": "Complete articles 1 through 20, including article headings and in-sequence explanatory notes. All four editions cover the same rights.",
        "whitespace_words": 2099,
        "words_with_letters": 2033,
        "gzip_ratio": 0.3309429903191108,
        "sha256": "09dbd40c6d399618e475a09a02fdc2bbe3c179cf0f8e3aa8880b00ef84c64339",
        "opening": "Artigo 1 Para efeitos da presente Convenção considera-se",
        "closing": "como à conveniência da continuidade de sua educação.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=c9deb241-5b50-4513-9c7e-e68d35a79969&resultType=text"
      },
      {
        "id": "crcpt",
        "title": "UNICEF Brazil, child-friendly Portuguese edition",
        "source": "https://www.unicef.org/brazil/cdc-versao-crianca",
        "bounds": "Complete articles 1 through 20, including article headings and in-sequence explanatory notes. All four editions cover the same rights.",
        "whitespace_words": 898,
        "words_with_letters": 871,
        "gzip_ratio": 0.38284408507646334,
        "sha256": "b7b5ba6c0f2034366e1c71932e730d298915ce478dea3f11138cd35c49d74bad",
        "opening": "Artigo 1: Definição de criança Uma criança é",
        "closing": "seu idioma e outros aspectos de sua vida.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=1e6ea97f-3311-4b47-9d4d-db9607f52027&resultType=text"
      },
      {
        "id": "lem",
        "title": "Stanisław Lem, Golem XIV, Polish lecture on evolution",
        "source": "https://lem.pl/home/czytelnia/fragment-golem14",
        "bounds": "Official Polish excerpt from first paragraph through complete paragraph.",
        "whitespace_words": 807,
        "words_with_letters": 788,
        "gzip_ratio": 0.5009412972787951,
        "sha256": "7e5174713dcb387c70dccd06a7e51779ac93e0bca30e16baf024437a1686f3e8",
        "opening": "Doszliście już do tego, że Ewolucja nie miała",
        "closing": "— „prawie że” — mówiąc o precyzji kodowej.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=3ba888e1-8211-4c86-9222-5b8f831e99b7&resultType=text"
      },
      {
        "id": "apa",
        "title": "College Board, 2019 AP Seminar individual written argument, sample A, sustainable agriculture in China",
        "source": "https://apcentral.collegeboard.org/media/pdf/ap19-apc-seminar-pt2.pdf",
        "bounds": "Printed student pages A2–A5, main prose with inline citations. Page furniture and marginal footnotes omitted.",
        "whitespace_words": 1003,
        "words_with_letters": 963,
        "gzip_ratio": 0.44064774922002675,
        "sha256": "192dfc914f0a9afe0f3931eb0cba964c212d3214c8400ceb85600295d3f37e8d",
        "opening": "The 21st century can as well be described",
        "closing": "managers of professional teams to make right decisions.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=5c8efd90-460d-4a99-8020-5465f881b6bc&resultType=text"
      },
      {
        "id": "apb",
        "title": "College Board, 2019 AP Seminar individual written argument, sample B, climate change",
        "source": "https://apcentral.collegeboard.org/media/pdf/ap19-apc-seminar-pt2.pdf",
        "bounds": "Printed student pages B1–B2, from title to end of the economic perspective paragraph on B2.",
        "whitespace_words": 836,
        "words_with_letters": 819,
        "gzip_ratio": 0.4617760617760618,
        "sha256": "afd9a315005b1cf232ed6e4e769f41000488e055417873b9f378a4213e1d4b5e",
        "opening": "What can we do about climate change? Introduction:",
        "closing": "to meet energy demand and use energy efficiently.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=3b34fcd0-2e76-4e66-96f8-eab57b22089b&resultType=text"
      },
      {
        "id": "apc",
        "title": "College Board, 2019 AP Seminar individual written argument, sample C, technological advancement and conservation",
        "source": "https://apcentral.collegeboard.org/media/pdf/ap19-apc-seminar-pt2.pdf",
        "bounds": "Printed student pages C1–C2, from topic heading through the paragraph ending “the time 560.”.",
        "whitespace_words": 878,
        "words_with_letters": 869,
        "gzip_ratio": 0.43412526997840173,
        "sha256": "1b2581114341cca84092e52a32cede20ece4a71003a407a2e4a15c9ebf574c29",
        "opening": "Topic: Improvement Research Question: Is it more beneficial",
        "closing": "compared to the price of the time 560.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=be3bdcfd-ca9d-4bf0-9442-7b4cae0d9acf&resultType=text"
      },
      {
        "id": "sec",
        "title": "U.S. Securities and Exchange Commission, A Plain English Handbook, 1998",
        "source": "https://www.sec.gov/files/pdf/handbook.pdf",
        "bounds": "Main text of Chapter 4 and opening of Chapter 5 through the third principle, printed pp. 11–15. Marginal callouts and running page furniture omitted.",
        "whitespace_words": 851,
        "words_with_letters": 846,
        "gzip_ratio": 0.4382217090069284,
        "sha256": "e6dbae89daff621db0618cec66519c3780afc4a54759fc0ce08029e86c549b1b",
        "opening": "Knowing the Information You Need to Disclose The",
        "closing": "This helps you identify and eliminate repetitious information.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=04f6e501-fd51-4e67-80ea-0ad89f6b973e&resultType=text"
      }
    ]
  },
  "published_work_round_2026_12_01": {
    "start_balance": 2754,
    "end_balance": 2675,
    "credits_charged": 79,
    "checks": [
      {
        "id": "driveway",
        "title": "Tao Lin, Driveway, Bear Parade, August 2006",
        "source": "https://www.bearparade.com/todaytheskyisblueandwhitewithbrightbluespotsandasmallpalemoonandiwilldestroyourrelationshiptoday/2006/08/driveway.html",
        "bounds": "Complete individual story, including its title.",
        "whitespace_words": 1072,
        "words_with_letters": 1068,
        "gzip_ratio": 0.4098007539041465,
        "sha256": "e96718f40312db25870b898f03037d3b30e3b128061ed76c32a3279d8fc41d92",
        "opening": "Driveway I’m home from college. It’s 3 a.m.",
        "closing": "leg or body, another unfeeling part of me.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=117e7b05-d4ea-41be-a73b-8402d5788002&resultType=text"
      },
      {
        "id": "drive",
        "title": "Tao Lin, Drive, Bear Parade, August 2006",
        "source": "https://www.bearparade.com/todaytheskyisblueandwhitewithbrightbluespotsandasmallpalemoonandiwilldestroyourrelationshiptoday/2006/08/drive.html",
        "bounds": "Complete individual story, including its title.",
        "whitespace_words": 1388,
        "words_with_letters": 1379,
        "gzip_ratio": 0.40869565217391307,
        "sha256": "71a9a0f87082b2500ae1a7b209f55494b149460a1247c788851d7fa82cc65d7d",
        "opening": "Drive I’m in the backseat. My mom is",
        "closing": "roll out in front, over the parking lot.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=6b4ebcd5-3e61-465e-9c08-977290a16d5a&resultType=text"
      },
      {
        "id": "richie",
        "title": "Tao Lin, Richie, Bear Parade, August 2006",
        "source": "https://www.bearparade.com/todaytheskyisblueandwhitewithbrightbluespotsandasmallpalemoonandiwilldestroyourrelationshiptoday/2006/08/richie.html",
        "bounds": "Complete individual story, including its title.",
        "whitespace_words": 1717,
        "words_with_letters": 1713,
        "gzip_ratio": 0.37340241796200346,
        "sha256": "a2f020183658e4299238fe9563f262334b228290f42c7d9a0c5962079236d7c3",
        "opening": "Richie Thursday night they kidnap me, my mom,",
        "closing": "to go back to the world or not?",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=59553ef4-782d-449d-a4fa-835bbf3ef530&resultType=text"
      },
      {
        "id": "subjectivity",
        "title": "David Chalmers, Subjectivity and Objectivity, 2005 archived annotated bibliography",
        "source": "https://consc.net/history/biblio/1.html#1.2a",
        "bounds": "Entire authored subsection, including citations and annotations in order. External lookup controls omitted.",
        "whitespace_words": 1448,
        "words_with_letters": 1359,
        "gzip_ratio": 0.40740372176335954,
        "sha256": "40974db2222f273573fdc3c7ccad8c2662ad62174e07c63d8cef1b4f847bb868",
        "opening": "1.2a Subjectivity and Objectivity (Nagel) [see also 1.3a]",
        "closing": "What it isn't like. American Philosophical Quarterly 33:23-42.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=34d7f983-eb15-4644-8ce6-2316ef7549d0&resultType=text"
      },
      {
        "id": "hardproblems",
        "title": "David Chalmers, Hard and Easy Problems, 2005 archived annotated bibliography",
        "source": "https://consc.net/history/biblio/1.html#1.2c",
        "bounds": "Entire authored subsection, including citations and annotations in order. External lookup controls omitted.",
        "whitespace_words": 927,
        "words_with_letters": 847,
        "gzip_ratio": 0.3715445884741527,
        "sha256": "4f7e02ae975a5412ee8e3c14954322de164f3b7a29882e064d28bced99e427c5",
        "opening": "1.2c `Hard' and `Easy' Problems (Chalmers) [see also",
        "closing": "where the physical world is present within consciousness,",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=4cfeb5f3-334b-4d33-bf77-f1079d0cb9b7&resultType=text"
      },
      {
        "id": "facing",
        "title": "David Chalmers, Facing Up to the Problem of Consciousness, 1995",
        "source": "https://consc.net/papers/facing.html",
        "bounds": "Complete section 2, The easy problems and the hard problem, including the original list.",
        "whitespace_words": 1051,
        "words_with_letters": 1045,
        "gzip_ratio": 0.3881680568427556,
        "sha256": "a10b23fcd22a2859e2c8055c662a480c37e726c0b77f1040ac4cb745cb15a5fe",
        "opening": "2 The easy problems and the hard problem",
        "closing": "of a bait-and-switch. The hard problem remains untouched.",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=5e4546bc-935d-4594-aab5-ba033642e86f&resultType=text"
      }
    ]
  },
  "current_evidence_sources": {
    "release": "https://www.pangram.com/research/model-card/pangram-4-1",
    "independent_report": "https://sentientsystems.live/pangram-ablation.html",
    "independent_report_limit": "2026 reply, 586 words, 62% AI; ineligible. Two additional short self-reported examples flagged citation passages.",
    "public_bot_dataset": "https://huggingface.co/datasets/bingbangboom/pangrambot-verdicts",
    "public_bot_dataset_limit": "Only one of 4,031 rows specifies version 4.1. That row was human and under 750 words.",
    "privacy": "Private dashboard checks; no outreach or bounty submission."
  },
  "language_round_2026_12_01": {
    "start_balance": 2675,
    "end_balance": 2637,
    "credits_charged": 38,
    "checks": [
      {
        "id": "hi",
        "language": "Hindi",
        "title": "Premchand, Sahitya ka Uddeshya, Hindi edition of the 1936 Lucknow address",
        "source": "https://hi.wikisource.org/wiki/साहित्य_का_उद्देश्य/1",
        "report": "https://www.pangram.com/history?id=5a0f5e02-e9c2-4a1b-9378-b41cbfe62922&resultType=text",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "dashboard_scanned_words": 1516,
        "verified_report_text_ignoring_whitespace": true,
        "whitespace_words": 831,
        "words_with_letters": 831,
        "gzip_ratio": 0.2510284303866898,
        "sha256": "f3eebb7e3cff7382ce31d964715804676ff4bb081f306d80eda65e073a20a525",
        "opening": "सज्जनो, यह सम्मेलन हमारे साहित्य के इतिहास में",
        "closing": "उसकी सुरुचि का ही प्रमाण हो सकता है।"
      },
      {
        "id": "ur",
        "language": "Urdu",
        "title": "Premchand, Adab ki gharaz o ghayat, Urdu edition of the 1936 Lucknow address",
        "source": "https://www.rekhta.org/articles/adab-ki-gharaz-o-ghaayat-premchand-articles?lang=ur",
        "report": "https://www.pangram.com/history?id=b11ca817-8d35-4ba0-814e-383ab4055f42&resultType=text",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "dashboard_scanned_words": 933,
        "verified_report_text_ignoring_whitespace": true,
        "whitespace_words": 926,
        "words_with_letters": 926,
        "gzip_ratio": 0.3336106489184692,
        "sha256": "f4273c023bb11d821c97d03f2bfa415b2ed3688321c7d45d6fe806945d147f9c",
        "opening": "حضرات! یہ جلسہ ہماری ادب کی تاریخ میں",
        "closing": "قدردانی رؤسا و امراء کے علاوہ کون کرسکتا۔"
      },
      {
        "id": "uk",
        "language": "Ukrainian",
        "title": "Ivan Franko, opening of Iz sekretiv poetychnoi tvorchosti (1898), transcribed from the 1979 collected edition",
        "source": "https://www.i-franko.name/uk/LitCriticism/1898/IzSekretivPoetTvorchosti/1VstupniUvagyProKrytyku.html",
        "report": "https://www.pangram.com/history?id=1883e003-23c7-4ac1-83ae-cd3c3d6a27d1&resultType=text",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "dashboard_scanned_words": 827,
        "verified_report_text_ignoring_whitespace": true,
        "whitespace_words": 827,
        "words_with_letters": 821,
        "gzip_ratio": 0.3405118601747815,
        "sha256": "8a3b7e25105ad604c0129238d7bbefa9c5182a22ead73461d1fb2d6cc1d400b5",
        "opening": "Певно, не раз тобі доводилося, шановний читачу, вичитувати",
        "closing": "само цікавою, як і всі інші роди літератури»."
      },
      {
        "id": "pt",
        "language": "Portuguese",
        "title": "Machado de Assis, Instinto de nacionalidade (1873), 1994 collected edition",
        "source": "https://machado.mec.gov.br/obra-completa-lista/item/download/95_a034209a67594696a9b556534ff73116",
        "report": "https://www.pangram.com/history?id=1593b776-a5c4-407f-9eed-10f152eb1cef&resultType=text",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "dashboard_scanned_words": 937,
        "verified_report_text_ignoring_whitespace": true,
        "whitespace_words": 922,
        "words_with_letters": 920,
        "gzip_ratio": 0.45686141304347827,
        "sha256": "1fb9c6612f9e06310986b2fbc12328bf1a041a81ffc7bff95e358f542a46aceb",
        "opening": "Quem examina a atual literatura brasileira reconhece-lhe logo,",
        "closing": "das primeiras obras desse fecundo e brilhante escritor."
      }
    ],
    "models_source": "https://www.pangram.com/research/model-card/pangram-4-1",
    "bilingual_editions": "https://franpritchett.com/00urdu/kafan/taraqqi_1936_speech/index.html",
    "offline_hindi_longer_excerpt": {
      "whitespace_words": 1087,
      "gzip_ratio": 0.24638098667626934,
      "submitted": false
    },
    "offline_cross_language_compression": {
      "source": "https://github.com/eric-muller/udhr/tree/51b6fe02ce618f3ca7903188baf386b3c4b12fed/data/udhr",
      "same_articles": "Articles 1–23 inclusive",
      "method": "Single-space normalized published headings and body, starting at Article 1. First 800 whitespace words in each published version plus a matched-article comparison. Python 3.15 default gzip.compress of UTF-8. No detector calls.",
      "results": {
        "por_BR": {
          "first_800_gzip_ratio": 0.3787017062169053,
          "same_articles_words": 979,
          "same_articles_gzip_ratio": 0.37225580655424756
        },
        "por_PT": {
          "first_800_gzip_ratio": 0.39681908548707756,
          "same_articles_words": 1018,
          "same_articles_gzip_ratio": 0.3925594319234332
        },
        "ukr": {
          "first_800_gzip_ratio": 0.2840725806451613,
          "same_articles_words": 907,
          "same_articles_gzip_ratio": 0.2801170109032887
        },
        "hin": {
          "first_800_gzip_ratio": 0.2130242825607064,
          "same_articles_words": 1160,
          "same_articles_gzip_ratio": 0.19988624873609706
        },
        "hun": {
          "first_800_gzip_ratio": 0.38681905892830637,
          "same_articles_words": 866,
          "same_articles_gzip_ratio": 0.3810500410172272
        },
        "ces": {
          "first_800_gzip_ratio": 0.41432655120228684,
          "same_articles_words": 856,
          "same_articles_gzip_ratio": 0.41168136020151136
        },
        "urd": {
          "first_800_gzip_ratio": 0.3223484242521197,
          "same_articles_words": 1214,
          "same_articles_gzip_ratio": 0.2977875642235504
        },
        "eng": {
          "first_800_gzip_ratio": 0.38654934003771213,
          "same_articles_words": 976,
          "same_articles_gzip_ratio": 0.379891119428377
        }
      }
    }
  },
  "modern_portuguese_indian_nigerian_round_2026_12_01": {
    "start_balance": 2637,
    "balance_after_first_8": 2571,
    "end_balance": 2510,
    "credits_charged": 127,
    "method": "Individually uploaded consecutive source excerpts in ordinary RTF files. Eligibility counted locally as whitespace words containing at least one letter, with Python 3.15 gzip.compress of the UTF-8 input. Pangram uses a separate word count. The amounts charged are the dashboard balance deltas. Percentages describe the whole-document report verdict.",
    "checks": [
      {
        "source": "https://s3.amazonaws.com/rd-marketing-objects/ebook_guia-mkt-conteudo/guia-definitivo-marketing-de-conteudo.pdf",
        "words": 788,
        "words_with_letters": 781,
        "gzip_ratio": 0.43760195758564435,
        "sha256": "e907b901c055fa132a02a09e092f04533ef31dae98dc8cdd3b2469056a9ff44b",
        "opening": "Para que serve o Marketing de Conteúdo Ok,",
        "closing": "serviços ou produtos da sua empresa mais tempo.",
        "title": "Resultados Digitais, O guia definitivo do Marketing de Conteúdo",
        "publication": "2016",
        "language": "Brazilian Portuguese",
        "dashboard_scanned_words": 793,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=b8cd55e1-e78f-455c-adce-0d5426ee0017&resultType=text"
      },
      {
        "source": "https://cdn2.hubspot.net/hubfs/355484/Ebooks%20MKTC/O%20Guia%20para%20cria%C3%A7%C3%A3o%20de%20Personas.pdf",
        "words": 854,
        "words_with_letters": 846,
        "gzip_ratio": 0.45394856830202446,
        "sha256": "4148bbcceb61bf43e37b9eb62a0e71b8778b19062d1521d6f833938c2115cc8c",
        "opening": "INTRODUÇÃO Apostar na produção de conteúdo como estratégia",
        "closing": "a melhor resposta para a dúvida do usuário.”",
        "title": "Rock Content, O Guia para Criação de Personas",
        "publication": "2017",
        "language": "Brazilian Portuguese",
        "dashboard_scanned_words": 860,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=49088624-0e2a-42d4-ab7c-e24a45f714fa&resultType=text"
      },
      {
        "source": "https://cipmoz.org/wp-content/uploads/2020/04/Ana%CC%81lise-do-Plano-Econo%CC%81mico-e-Social-e-Orc%CC%A7amento-do-Estado-de-2020.pdf",
        "words": 804,
        "words_with_letters": 785,
        "gzip_ratio": 0.438160469667319,
        "sha256": "27bee15ec2296af2226d26ace59b2852321389ab6f3bdc7a3b4929fc03ac9e04",
        "opening": "Resumo Os objectivos e os pilares do PES",
        "closing": "governo se propõe operar nos próximos cinco anos.",
        "title": "Constantino Pedro Marrengula, budget analysis for CIP",
        "publication": "2020",
        "language": "Mozambican Portuguese",
        "dashboard_scanned_words": 817,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=32c3d860-2e7c-4cff-bad5-424d1afb1569&resultType=text"
      },
      {
        "source": "https://ndtv.in/blogs/prime-time-with-ravish-kumar-on-india-education-system-1769964",
        "words": 794,
        "words_with_letters": 793,
        "gzip_ratio": 0.2544674767691208,
        "sha256": "b7576d15fa03697aa24de31c1f748f523ed5f7f30c6ad389b3a2d30e0084c938",
        "opening": "राजनीति ने देश के मीडिया का सिलेबल तय",
        "closing": "मिनट में जगह पर पहुंच रहे हैं सर.",
        "title": "Ravish Kumar, Prime Time on Indian education",
        "publication": "2017",
        "language": "Hindi",
        "dashboard_scanned_words": 1349,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=82476ee5-b0e2-467b-ba4e-6fb34939975c&resultType=text"
      },
      {
        "source": "https://www.neerajmusafir.com/2013/07/ladakh-cycle-trip.html",
        "words": 765,
        "words_with_letters": 765,
        "gzip_ratio": 0.25686641697877655,
        "sha256": "32cb7ab01d4d2302e9eac702fc93881266e6d180000a28a4fef23e5849e4d297",
        "opening": "दृश्य एक: ‘‘हेलो, यू आर फ्रॉम?” “दिल्ली।” “व्हेयर",
        "closing": "से इन पहाड़ों को पार कर रहे हो।”",
        "title": "Neeraj Musafir, Ladakh cycle journey",
        "publication": "2013",
        "language": "Hindi",
        "dashboard_scanned_words": 1261,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=49600492-7439-4ee0-a9da-79f333006d60&resultType=text"
      },
      {
        "source": "https://hindimehelp.com/new-bloggers-tips/",
        "words": 779,
        "words_with_letters": 768,
        "gzip_ratio": 0.4463305042436346,
        "sha256": "5257c86b6ab6714c2fbd16e17e87bfa987937d4adbff1e91e94a58da1e0d7073",
        "opening": "Success Hone Ke Tips New Bloggers ke Liye",
        "closing": "aur apne blog ko share krte rhna chahiye.",
        "title": "Rohit Mewada, New Bloggers Ke Liye 8 Important Tips",
        "publication": "2019, last modified 2021",
        "language": "Romanized Hindi and English",
        "dashboard_scanned_words": 778,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=9e8c7763-4e0b-4e83-a344-8f79ee0a1e91&resultType=text"
      },
      {
        "source": "https://images.assettype.com/filmcompanion/2022-10/52fc68d9-9520-429e-8b1f-b0733ae77053/Masaan_Movie_Script_Film_Companion.pdf",
        "words": 805,
        "words_with_letters": 781,
        "gzip_ratio": 0.5170380078636959,
        "sha256": "d6f04f77d379005d45c86c935b4c538a9a21b16784628478641244cdc7cc8cc6",
        "opening": "EXT. GANGES MIRZAPUR - DAY 18 A stone",
        "closing": "from under-water and putting them in his mouth.",
        "title": "Varun Grover, Masaan screenplay",
        "publication": "2014 draft, publicly available by 2017",
        "language": "English stage directions and Romanized Hindi dialogue",
        "dashboard_scanned_words": 836,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=76be3f5c-14bc-481d-8f08-ee41afc491de&resultType=text",
        "contemporary_publication_record": "https://newsd.in/acclaimed-movie-masaans-script-can-be-downloaded-now/"
      },
      {
        "source": "https://www.insightsonindia.com/2016/06/04/essay-strategy-essay-topper-chandra-mohan-garg-rank-25-essay-marks-149-cse-2015/",
        "words": 789,
        "words_with_letters": 766,
        "gzip_ratio": 0.4683598794662075,
        "sha256": "0e11eb00fc11b1fb7fd021ac79c5626718834782eb732742e82eaf4a14150ef4",
        "opening": "Essay is the most taken for granted area",
        "closing": "this race we lose the flow of essay.",
        "title": "Chandra Mohan Garg, Essay Strategy",
        "publication": "2016",
        "language": "Indian English",
        "dashboard_scanned_words": 794,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=44c47e27-197c-42b7-9722-584ef34370de&resultType=text"
      },
      {
        "source": "https://dorityalumni.org/meet-the-next-chimamanda-ngozi-adichie/",
        "words": 776,
        "words_with_letters": 772,
        "gzip_ratio": 0.46535087719298246,
        "sha256": "f6077e47f8243a82fee983e0edf03a61fe87036a979fca6012607337e0b6029e",
        "opening": "What are your thoughts about western stereotypes about",
        "closing": "books and articles have you written so far?",
        "title": "Pleasures Magazine interview with Nkem Ndem",
        "publication": "2017",
        "language": "Nigerian English",
        "dashboard_scanned_words": 789,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=3f3c7fad-31ce-4639-a52c-28db1165e068&resultType=text",
        "delve_in_passage": 1,
        "also_contains": "multifaceted"
      },
      {
        "source": "https://brittlepaper.com/2017/06/interview-arinze-ifeakandu-2017-caine-prize-shortlistee-ebenezer-agu/",
        "words": 777,
        "words_with_letters": 772,
        "gzip_ratio": 0.46459109844332386,
        "sha256": "4938979e2e8ba3fbc6b5899a03ef12f6b5d3482bb099f4ef4568e5660efbdd3c",
        "opening": "Interviewer ‘God’s Children’ raises both forgiveness and the",
        "closing": "youngest from her shortlisting in 2002 at 25.",
        "title": "Ebenezer Agu interviews Arinze Ifeakandu in Brittle Paper",
        "publication": "2017",
        "language": "Nigerian English",
        "dashboard_scanned_words": 803,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=6d7dcc13-d096-45b1-977f-af25752924ef&resultType=text",
        "delve_in_passage": 1
      },
      {
        "source": "https://lawcarenigeria.com/ocheja-emmanuel-dangana-anor-v-hon-atai-aidoko-ali-usman-ors-2012/",
        "words": 837,
        "words_with_letters": 781,
        "gzip_ratio": 0.37686939182452645,
        "sha256": "075e311cfb3de9ad38857cd40896d48c1c8b024665e211710c8431c025606027",
        "opening": "In preparation for the 2011 General Elections, the",
        "closing": "appellant against the competence of the appeal below.",
        "title": "Nigerian Supreme Court, Ocheja Emmanuel Dangana judgment",
        "publication": "2012, online report 2019",
        "language": "Nigerian English",
        "dashboard_scanned_words": 851,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=2770f2c2-7176-458c-8a96-64c2a438c710&resultType=text",
        "delve_in_passage": 1
      },
      {
        "source": "https://lawcarenigeria.com/sifax-nigeria-limited-ors-v-migfo-nigeria-limited-anor-2015/",
        "words": 875,
        "words_with_letters": 794,
        "gzip_ratio": 0.4699859465970689,
        "sha256": "7918898ed9293ba909063ef73c5ec47f926758b4ca9f0e1e27b9d91afacaf328",
        "opening": "Secondly, the issue was not appealed against or",
        "closing": "exempted by Section 13 of the Limitation Law.",
        "title": "Court of Appeal, Sifax Nigeria Ltd v Migfo Nigeria Ltd",
        "publication": "2015",
        "language": "Nigerian English",
        "dashboard_scanned_words": 908,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=f09d4b21-3742-4f4d-81c3-eba814ee954b&resultType=text",
        "delve_in_passage": 1
      },
      {
        "source": "https://www.unilorin.edu.ng/wp-content/uploads/2025/01/156.pdf",
        "words": 804,
        "words_with_letters": 797,
        "gzip_ratio": 0.4880694143167028,
        "sha256": "c9f078d098e12d0b3691bc2c9b9af4ff79cec2e036dd35f173548f9b25b60445",
        "opening": "Today, some twelve thousand, four hundred and nineteen",
        "closing": "and contents as well as in the rhetoric.",
        "title": "Badmas Olanrewaju Yusuf, University of Ilorin inaugural lecture",
        "publication": "2015",
        "language": "Nigerian English",
        "dashboard_scanned_words": 851,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=47fc56a4-8172-4d37-a18c-7879b6d0811b&resultType=text",
        "delve_in_passage": 1
      },
      {
        "source": "https://www.infoteca.cnptia.embrapa.br/handle/doc/1106165",
        "words": 863,
        "words_with_letters": 769,
        "gzip_ratio": 0.3543715358483819,
        "sha256": "1125d799580e2f225628dfc605d6a386719898061b46c6f683d1940d5896ea05",
        "opening": "474 Qual é a quantidade produzida e a",
        "closing": "principais formas de consumo do coqueiro-anão no Brasil?",
        "title": "Manuel Alberto Gutierrez Cuenca, Economia, in Embrapa’s Coco",
        "publication": "2018",
        "language": "Brazilian Portuguese",
        "dashboard_scanned_words": 940,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=d9ea5fe5-c7a4-410d-8133-a21cac24e060&resultType=text"
      },
      {
        "source": "https://wagtail.ruralindiaonline.org/en/articles/%E0%A4%B2%E0%A5%89%E0%A4%95%E0%A4%A1%E0%A4%BE%E0%A4%89%E0%A4%A8-%E0%A4%AE%E0%A5%87%E0%A4%82-%E0%A4%A8%E0%A4%BE%E0%A4%87%E0%A4%AF%E0%A5%8B%E0%A4%82-%E0%A4%95%E0%A4%BE-%E0%A4%B9%E0%A4%BE%E0%A4%B2/",
        "words": 814,
        "words_with_letters": 775,
        "gzip_ratio": 0.2657109190887667,
        "sha256": "60f3fc6ccf85169e745ea244f448f8986650fd9ba67bb644d41365dc585548f7",
        "opening": "1957 में रिलीज़ होने वाली फिल्म, प्यासा, में",
        "closing": "किलो मसूर दाल, चीनी और मूंगफली शामिल हैं।",
        "title": "Ira Deulgaonkar, PARI report on barbers during lockdown, translated by Mohammad Qamar Tabrez",
        "publication": "2020",
        "language": "Hindi, credited translation",
        "dashboard_scanned_words": 1408,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=bbb7fdd9-27bd-4569-a1b0-e916c049415b&resultType=text"
      }
    ],
    "sources_for_interpretation": [
      "https://www.pangram.com/research/model-card/pangram-4-1",
      "https://aclanthology.org/2026.latechclfl-1.13/",
      "https://pmc.ncbi.nlm.nih.gov/articles/PMC12219543/"
    ]
  },
  "fusion_and_archival_round_2026_12_01": {
    "opening_credits": 2510,
    "closing_credits": 2451,
    "credits_used": 59,
    "original_fusion_lead": {
      "author": "Anson Biggs",
      "author_comment": "https://x.com/AnsonBiggs/status/2096427691452887230",
      "report_source": "https://x.com/bcantrill/status/2096430068218384460",
      "public_report": "https://www.pangram.com/history/d55c1ef0-5c7a-4b13-89e2-322b55c74067?ucc=bx2WphneFin",
      "model": "Pangram 4.0",
      "scanned_words": 537,
      "percent_ai": 83,
      "medium_2018": "https://ansonbiggs.medium.com/biggest-rules-of-modeling-in-fusion-360-1b112784eb7b",
      "dev_2026": "https://dev.to/misterbiggs/simplifying-fusion-360-for-beginners-3od4",
      "dev_published": "2026-02-24T06:40:33Z",
      "observation": "Wording of the Z-axis section and components section matches the 2026 DEV cross-post. The 2018 Medium article gives the same advice in different wording. Pre-2022 publication of the flagged version is unverified."
    },
    "results": [
      {
        "key": "timeline",
        "title": "Kevin Kennedy, 8 Fusion 360 Timeline Tips You MUST Know",
        "publication_or_capture": "2018-09-12",
        "source": "https://productdesignonline.com/tips-and-tricks/8-fusion-360-timeline-tips-you-must-know/",
        "dashboard_scanned_words": 1148,
        "credits": 12,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=66a99ee5-67c5-426e-9bd8-a2fb54d43680&resultType=text",
        "whitespace_words": 1125,
        "words_with_letters": 1100,
        "gzip_ratio": 0.36234567901234566,
        "sha256": "5e54647edb1887a89692c90a5cfdb035fa00ef1a4331bd7edf97c6e8aa20956c",
        "opening": "The Fusion 360 timeline is the bar",
        "closing": "can cause more errors than it fixes."
      },
      {
        "key": "hackaday",
        "title": "Gerrit Coetzee, Making Parametric Models in Fusion 360",
        "publication_or_capture": "2016-02-02",
        "source": "https://hackaday.com/2016/02/02/making-parametric-models-in-fusion-360/",
        "dashboard_scanned_words": 1177,
        "credits": 12,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=cfd4cba8-bed3-48f9-b6f6-8bae38737434&resultType=text",
        "whitespace_words": 1144,
        "words_with_letters": 1131,
        "gzip_ratio": 0.4325,
        "sha256": "80f14c81d4a3a132201c1974a35979100f764dfabb2429b9ef162302f4268aeb",
        "opening": "We all know and love OpenSCAD for",
        "closing": "the tiny boxes. Only a little overboard!"
      },
      {
        "key": "doering",
        "title": "Peter Doering and Jeff Strater, Fusion 360 – Modeling Tips from the Experts, pp. 3–6",
        "publication_or_capture": "2016",
        "source": "https://static.au-uw2-prd.autodesk.com/handout_20709_PD20709-Doering-AU2016.pdf",
        "dashboard_scanned_words": 876,
        "credits": 9,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=639ce7d2-d260-4499-bafd-199701e98dda&resultType=text",
        "whitespace_words": 890,
        "words_with_letters": 836,
        "gzip_ratio": 0.4165893486732232,
        "sha256": "a64797233c9809d5043869e1532aaefa59450078e66080afcd2a1f4969d5d3af",
        "opening": "Modeling Workflows - what to start with",
        "closing": "resources Youtube Quick TIP Another web source"
      },
      {
        "key": "johnson",
        "title": "Ryan Johnson, Fusion 360 Assemblies Explained for the Traditional CAD Designer, pp. 3–6",
        "publication_or_capture": "2018",
        "source": "https://static.au-uw2-prd.autodesk.com/Class_Handout_MFG195543_Fusion_360_Assemblies_Explained_for_the_Traditional_CAD_Designer_Ryan_Johnson.pdf",
        "dashboard_scanned_words": 878,
        "credits": 9,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=13a43aff-df21-43da-81bc-1150bb66732a&resultType=text",
        "whitespace_words": 862,
        "words_with_letters": 841,
        "gzip_ratio": 0.41729174891433085,
        "sha256": "1557d69311dcf01dfca7904e3031ee12b20ba294418ef31c93524487d743d52c",
        "opening": "Working with Fusion 360’s single design file",
        "closing": "THERMAL SIMULATION) DID NOT USE MULTIPLE COMPONENTS"
      },
      {
        "key": "tulane",
        "title": "Afsheen Sajjadi, Tulane MakerSpace Autodesk Fusion 360 Guide, opening passage",
        "publication_or_capture": "2018",
        "source": "https://makerspace.tulane.edu/images/2/23/Fusion_360_Guide_4-11-18.pdf",
        "dashboard_scanned_words": 833,
        "credits": 9,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=9560ae22-9e92-47c3-95eb-86dab99fd670&resultType=text",
        "whitespace_words": 814,
        "words_with_letters": 806,
        "gzip_ratio": 0.4471722928540114,
        "sha256": "6cd66beb821f2da1b403d7db628283c47c77a9faa19c1c19a251fb2293e681d2",
        "opening": "Tulane MakerSpace: Autodesk Fusion 360 Guide In",
        "closing": "on their neck from left to right."
      },
      {
        "key": "bride",
        "title": "What To Consider When Choosing Your Bridal Hair",
        "publication_or_capture": "2021-02-24 (Common Crawl capture)",
        "source": "https://we.riseup.net/hairspecialist/what-to-consider-when-choosing-your-bridal-hair",
        "dashboard_scanned_words": 787,
        "credits": 8,
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=5d4e08d4-2b43-4ebb-9939-0287ee9ecac6&resultType=text",
        "whitespace_words": 750,
        "gzip_ratio": 0.3626512096774194,
        "sha256": "64373e4ec501d050519994a04b00b3c7e7c6982cd3d0416b026140d4df11794b",
        "capture_record": "urn:uuid:ffe842b1-72e1-496e-b399-343eb45546f5",
        "count_note": "742 body words plus the original eight-word title"
      }
    ]
  },
  "report_tracing_2026_12_01": {
    "previous_ledger_balance": 2451,
    "observed_before_nist": 2367,
    "last_displayed_account_balance": 2330,
    "nist_estimated_credits": 27,
    "nist_itemized_final_charge": null,
    "accounting_note": "Account balance changed between observations. The change from 2451 to 2330 is not attributable to this one scan. 670 is the net difference from the original 3000 balance.",
    "checks": [
      {
        "title": "NIST SP 800-63-3, complete section 5, Digital Identity Risk Management",
        "source": "https://github.com/usnistgov/800-63-3/blob/ec36bfc178e30d5b4cc45a1d0cbcc1733ba5d985/sp800-63-3/sec5_DIRM.md",
        "publication_revision": "2017-06-26",
        "source_commit": "ec36bfc178e30d5b4cc45a1d0cbcc1733ba5d985",
        "whitespace_words": 2708,
        "dashboard_scanned_words": 2745,
        "gzip_ratio": 0.32082152974504247,
        "sha256": "ab512dd489c6c85e5f3ffc23179c879376a14ad02d36db9f3e4787b83bdac8b2",
        "model": "Pangram 4.1",
        "percent_ai": 0,
        "percent_assisted": 0,
        "percent_human": 100,
        "report": "https://www.pangram.com/history?id=64519623-c98f-45fe-8c82-0029973cdfd2&resultType=text",
        "prior_report_log": "https://github.com/petersmithai/ai-detection-benchmark/blob/705576ecf461f141db07a8910ffb5a464b66bc18/data/cycles/2026-08/run-logs/pangram.csv",
        "prior_sample": "C082, 562 words, unknown boundaries; 4.0 combined coverage 100% and 90.85% across two readings. The 4.1 result is for the whole section."
      }
    ],
    "other_leads": [
      {
        "name": "La ciudad y los perros",
        "source": "https://pausaambar.com/pangram-y-la-duda-pirata/",
        "status": "About 30% self-reported; scanned excerpt, word count, exact model and share link absent."
      },
      {
        "name": "IETF SCITT email",
        "source": "https://datatracker.ietf.org/meeting/127/materials/slides-127-genarea-ai-generated-text-on-ietf-mailing-lists-00",
        "archive": "https://mailarchive.ietf.org/arch/msg/scitt/WqjuPVK3SAYIDJ-6sFb4YJUeg88/",
        "status": "4.1 example matched by Message-ID to a dated August 20, 2026 thread; no qualifying pre-2022 publication located."
      },
      {
        "name": "Independent pre-2020 search",
        "source": "https://huggingface.co/lhallee/ai-vs-human-checker",
        "status": "All ten high-ranked archival passages (~780 words each) from a 273,122-passage pool returned Human."
      }
    ]
  },
  "total_credits_spent_basis": "Net account change from the original 3000 credits. Includes activity outside the documented scans."
}
```

