# Pangram already mined the bounty's hunting ground

Pangram 4.1 is this strong on old human text because it was built by hunting for exactly what the bounty asks for. Pangram trains on pre-2022 human text, runs each candidate model over internet-scale reserves to find human documents it wrongly flags, pairs those with AI-written "mirrors" and retrains from scratch, so the open corpora a hunter can reach have probably been trained on or mined already ([Pangram 4 technical report §4.2](https://pangram-public.s3.us-east-1.amazonaws.com/pdf/pangram_4_technical_report.pdf)). The bounty bar also sits far above Pangram's own error definition: the vendor counts a document as a false positive once more than 10% of it is flagged, while the bounty needs 75% across 750 words. The research found **no verifiable public report of natural pre-2022 human text of 750+ words scoring above zero on 4.1**, other than the excluded Tao Lin poem. As of 2 December 2026 the bounty is open and unclaimed in public ([form](https://docs.google.com/forms/d/e/1FAIpQLSet3W5yqS8g93SpZ7qyvaaw2uOq3ihtFNl3TWu19DUCcNIsrA/viewform)). The best remaining route costs no credits: nine public 4.1 reports already show 75%+ on 750+ words and carry no date evidence, so each needs only a pre-2022 source for its wording. The odds are low, because that feed is mostly people checking text they already suspect is AI. Blind scanning is worse: 2,330 credits buy about 290 bounty-length scans against a base rate near 1 in 10,000 for any flag at all, a chance under 3%.

Evidence tags used below: **page opened** (a researcher read the page), **file inspected** (a researcher downloaded and parsed the data), **secondhand** (search snippet or someone else's description only). Version tags say which model a statement was made about.

## Why 4.1 almost never flags old human text

**The model is trained against its own false positives.** After training a candidate, Pangram runs it over "a large pool of reserved data to find hard negatives: human text that the current checkpoint labels as AI", mirrors those texts with AI versions on the same topic, and retrains from scratch. This is 4.0 documentation; the 4.1 card says training and inference are "No change from Pangram 4" ([technical report §4.2](https://pangram-public.s3.us-east-1.amazonaws.com/pdf/pangram_4_technical_report.pdf); [4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1); both page opened). A pre-4 blog post from September 2025 calls this mining "the main reason we are able to drive our false positive rate down to near-zero" and says the search runs over "Internet-scale datasets like the ones used to train LLMs" ([Pangram blog](https://www.pangram.com/blog/all-about-false-positives-in-ai-detectors), page opened).

**Three more controls sit on top, all described for pre-4 models.** Errors on human documents are penalised "by a much heavier factor" than errors on AI documents. The threshold is calibrated on "millions of documents". A release gate blocks deployment if the model fails any unit test on documents such as the Declaration of Independence and famous lines from literature, and separate challenge sets include previously reported false positives ([Pangram blog](https://www.pangram.com/blog/all-about-false-positives-in-ai-detectors), page opened). Whether each still applies unchanged to 4.1 is not stated, but it explains why canonical texts are a dead end.

**The decoder favours all-or-nothing verdicts.** In 4.0, overlapping 512-token windows are averaged, a smoothing decoder penalises label changes between neighbouring tokens, each sentence takes its majority label, and runs shorter than about two sentences are merged into a neighbour ([technical report §4.3](https://pangram-public.s3.us-east-1.amazonaws.com/pdf/pangram_4_technical_report.pdf); [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4); page opened). The researchers infer that flags on human text are therefore either tiny fragments or near-total. The Moby-Dick release supports the first half: its highest window score across 212,058 words on 4.1 was 1.47 × 10⁻¹¹, so there is no near-miss gradient to climb ([repo](https://github.com/carterkalchik/moby-dick-pangram), file inspected).

**What 4.1 itself changed.** The card lists two changes: unintended verdict flips under small edits fell from 1.08% to 0.15% across 29,103 paired edits, and the dashboard signals less certainty under 150 words. It also says the headline false-positive rate was calibrated back "to roughly 1 in 10,000" ([4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1), page opened). The flip-rate drop is the researchers' best explanation for why borderline 4.0 flags vanish on 4.1; that reading is an inference, not a Pangram statement.

**The bounty bar is much higher than the published error rate.** The 70-in-781,981 English figure counts any document whose headline label is not Human, and that label stays Human only while at least 90% of characters are human ([4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1); [Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4); page opened). A document with 11% flagged is in the 70. Length helps Pangram too: its published rate falls from 0.02% at 50–99 words to 0.004% at 250–499 words, with nothing published above 499 ([Pangram accuracy post](https://www.pangram.com/blog/is-pangram-accurate), page opened; the model version of that table is not stated).

**Independent results agree.** A University of Washington study found 2 of 20,100 pre-2022 crawl pages labelled AI or Mixed by "Pangram 4" ([arXiv 2610.36631](https://arxiv.org/html/2610.36631v1#S4.SS2.SSS3), file inspected). An independent test on 89,903 pre-2022 documents found one 4.0 detection, a Reddit post listing Street Fighter V input combinations; 11 of the 14 flagged windows it examined were "blobs of formatted and unformatted data and lists, not stylistic prose" ([Substack](https://dispatchesfromtheautismwars.substack.com/p/is-ai-detection-software-biased-against), page opened). Every documented flag on old text whose content is known is extreme repetition, formatted data or an OCR artefact, which are the classes the rules exclude.

**Two explanations remain hypotheses.** Critics suggest Pangram is partly a "text age" classifier, or that old text scores human because it was in the training data ([Bluesky](https://bsky.app/profile/titotal.bsky.social/post/3n3lrh3ulzs27), page opened). No data supports either. A scan of 45 out-of-print books (2,883,616 words) found only OCR-invented tables, which argues against the in-sample explanation, though that test predates 4.0 and a commenter disputes that the books were undigitized ([VeryFinePrint](https://veryfineprint.substack.com/p/scanning-for-pangram-errors), page opened).

## Six routes, ranked by distance from an existing 4.1 flag

The ranking puts first the routes where a 4.1 flag of 75%+ already exists and one piece is missing. No route has good odds. I state the odds as my judgement from the evidence; none is measured.

| Rank | Route | Credits | Realistic odds |
|---|---|---|---|
| 1 | Trace the nine undated public 4.1 reports to a pre-2022 source | 0 to trace; 8–9 per confirming scan | Low |
| 2 | Resolve share links other hunters post, starting with the X replies | 0 | Low, and a posted hit is probably already submitted |
| 3 | Wait for the University of Washington data release | 0, then about 16 | Low |
| 4 | Use older-model flag lists as a prefilter | 0 to inspect; 8–15 per candidate | Very low |
| 5 | Partial-repetition literary text just above the gzip floor | About 8 per test | Low, with a real risk of being ruled ineligible |
| 6 | Credit-funded sweep of the vendor's highest-rate prose classes | All 2,330 for about 290 scans | Under 3% blind |

### 1. Trace the nine undated public 4.1 reports

**What it is.** The Wayback Machine has archived 277 publicly shared report IDs since 19 October 2026, and each public report's full text and scores can be read without a login (details in the reference section). Of the 196 reports on 4.1, 27 have 75%+ combined coverage on 750+ words. Seventeen of those are provably post-2021. Ten have no date evidence, and one of the ten is a word-shuffled test, which leaves nine.

**Evidence status.** File inspected: the researcher parsed all 277 responses, and I re-ran the counts offline from the saved files with the same result. Model 4.1, word count and coverage are read from each report's own JSON. "No date evidence" means only that the text contains no year after 2021 and a Wikipedia title search found no article under that exact name. It does not show the text is old, and it does not show it is human.

**Missing piece.** A dated publication on or before 31 December 2021 containing the same wording, for any one of the nine. The notes record two unfinished checks: the phrack.org index could not be read for the two e-zine titles, and only one story's opening line and one e-zine title were searched. A third check is my suggestion, not the notes': the encyclopedia-style texts were searched under their exact titles only, so variant titles and the revision live on 31 December 2021 are untested (the method the researcher used to rule out the Cosmere and Rust texts). The German wording itself needs a pre-2022 publication. An older Dutch or French article on the same subject would close a draft, not qualify it.

**Cost.** Zero credits to trace. If a source is found, one stand-alone scan of the exact historical passage costs 8 credits for up to 800 words and 9 for 801–900, by Pangram's count.

**Main way it fails.** The text turns out to be 2026 AI writing, so the flag is a true positive. The researcher's reading is that people share these links to show that current text is AI-written. Four e-zine articles were scanned in one batch on 20 November, and the other two cite 2023–2026 dates or discuss LLMs, so the batch looks like a current issue. The German drafts on Dutch and French subjects could be new translations (my inference; the notes did not test it), and a machine translation is ineligible even if its source is old. The e-zine articles also contain long code listings that invite the "formulaic" exclusion.

| Report | Words | AI + assisted % | Whole-text gzip | What the text is |
|---|---|---|---|---|
| [19e11e51](https://www.pangram.com/history/19e11e51-187c-4407-b153-ee8bff4d74b1) | 4,648 | 92.9 | 0.379 | E-zine article in Phrack layout, "Semantic Abuse of the Linux IIO Subsystem", byline Salah Triki; no year anywhere in the text |
| [22acdf5f](https://www.pangram.com/history/22acdf5f-c0b7-4e0a-a4dc-7aa833b0fbd5) | 11,509 | 83.0 | 0.298 | E-zine article in Phrack layout, "The Art of Staying Hidden", byline MatheuZSecurity; covers eBPF and io_uring, so 2019 or later |
| [4e55159a](https://www.pangram.com/history/4e55159a-b6fd-4ef6-b77b-8bebff8532b7) | 1,765 | 97.5 | 0.341 | German encyclopedia-style text, "Die Schultz-Hencke-Heime sind…"; latest year mentioned is 2013 |
| [88581039](https://www.pangram.com/history/88581039-fba2-49ec-89a1-e3ef22d3e586) | 769 | 87.2 | 0.486 | German encyclopedia-style text, "Die Willemswerf ist ein markantes…" |
| [9e4ba4ff](https://www.pangram.com/history/9e4ba4ff-c51e-4db1-a02d-3c4af000f257) | 771 | 79.3 (60.7 + 18.6) | 0.455 | German encyclopedia-style text, "Das Musée d'Histoire de Marseille…"; latest year mentioned is 2019 |
| [73e7cede](https://www.pangram.com/history/73e7cede-08dc-4e39-8aac-a86ba5c3d267) | 1,190 | 100.0 | 0.450 | English Wikipedia-style text, "# McFarlan Twin Valve Six" |
| [75489396](https://www.pangram.com/history/75489396-6046-4416-9f1b-2c6f631b2646) | 1,062 | 96.5 | 0.375 | English Wikipedia-style text, "# Whale migration" |
| [929c1bf7](https://www.pangram.com/history/929c1bf7-c59d-41c5-b738-b8248d781675) | 1,298 | 88.0 | 0.435 | Fan-fiction-style story, "Sandrone had already decided that today would be another…" |
| [aa32b03e](https://www.pangram.com/history/aa32b03e-4159-430c-87e0-891cd653d271) | 3,621 | 100.0 | 0.432 | Short story, "The money poured out from Father's pockets faster than he…"; exact-phrase search found no source |
| [b20b0fc5](https://www.pangram.com/history/b20b0fc5-4e53-40c1-9360-2c14bbd1c65c) | 824 | 100.0 | 0.328 | Word-shuffled test input, exactly 750 whitespace-separated words; altered text, so closed |
| [ce8af0ea](https://www.pangram.com/history/ce8af0ea-7c8e-4a32-b41d-e2e769785c74) (near miss) | 1,926 | 74.7 | 0.422 | German encyclopedia-style text, "Geschlossene Venerologische Stationen…"; one flagged run of 811 words; latest year mentioned is 1990, but the closing lines refer to work that began in the mid-2010s, so it was written after about 2015 |

Word counts and percentages are from each report's JSON. The gzip ratios, bylines and "latest year" remarks are from my own offline read of the saved JSON. The ratios cover the whole scanned text and were computed with Python 3.14.6 instead of 3.15, so treat them as a guide. The 17 dated reports are listed in the research notes and are not repeated here.

### 2. Resolve share links that other hunters post

**What it is.** Any public Pangram share link can be resolved to its exact text, model version and coverage through the JSON endpoint. Round-two attempts with report links are most likely posted as replies and quote-posts under the X announcement, which had 75 replies and 80 quotes when fetched ([announcement](https://x.com/max_spero_/status/2127543031503179814)).

**Evidence status.** The endpoint is verified (file inspected, 277 responses). The X replies and quote-posts were not readable by any researcher. Bluesky replies were read in full and contain no qualifying report. A further 157 report IDs linked from Hacker News comments were found but not fetched; the comments around them concern 2026 text ([HN search](https://hn.algolia.com/api/v1/search_by_date?query=%22pangram.com%2Fhistory%22&hitsPerPage=200)).

**Missing piece.** The links themselves, which sit behind an X login.

**Cost.** Zero credits. Each resolved link is one more anonymous request to Pangram.

**Main way it fails.** The first eligible submission by form timestamp wins, so a qualifying report someone posts publicly has almost certainly been submitted already. What this route realistically yields is a text class that flags on 4.1, and any clarification the organizer gave on version, language, word counting or trimming.

### 3. Wait for the University of Washington data release

**What it is.** The study's two flagged control pages from 2019–2021 crawls are the only independently documented "Pangram 4" flags on pre-2022 web pages. The authors pledge to release "the sampled page texts with their detector scores and labels" on publication ([arXiv 2610.36631, reproducibility statement](https://arxiv.org/html/2610.36631v1)).

**Evidence status.** File inspected (the paper's TeX source). No release exists: the paper is still v1, and searches of GitHub, Hugging Face and Zenodo found nothing ([arXiv listing](https://arxiv.org/abs/2610.36631)).

**Missing piece.** The release, which is tied to journal or conference acceptance with no date.

**Cost.** Zero while waiting, then about 16 credits to re-scan both pages on 4.1.

**Main way it fails.** It does not arrive before 31 March 2027. Even if it does, the notes narrow this lead in three ways. A "flag" here means AI or Mixed, not 75%. Inputs were capped at 750 words, so the full page must be at least that long and still flag when scanned again. The run was in October 2026, when the API moved from 4.0 to 4.1 around 19–20 October, so the flags could be 4.0 ([independent repo noting the switch](https://github.com/lcbasler/az-voter-guide-ai-screen/blob/abc326effeada9e320a560b083619f67263e7efa/README.md), file inspected).

### 4. Use older-model flag lists as a prefilter

**What it is.** A few public sources tie older Pangram flags to named, dated corpora, which gives candidates a better prior than blind sampling. A Pangram-co-authored newspaper study reports 5 of 5,029 opinion articles from before December 2022 flagged on Pangram v2 and says it releases article links ([arXiv 2510.18774v4](https://arxiv.org/html/2510.18774v4), page opened). Two Hugging Face datasets carry per-article labels from Pangram 3.3 for 53,138 opinion pieces and 377,790 news articles ([ainews-opinions](https://huggingface.co/datasets/jjrussell10/ainews-opinions), dataset card only). Pangram's blog reports about 1 in 1,000 ICLR 2022 peer reviews labelled lightly AI-edited by its EditLens model ([Pangram blog](https://www.pangram.com/blog/pangram-predicts-21-of-iclr-reviews-are-ai-generated), page opened). Freddie deBoer has a publicly linked Pangram 3.3 flag on a 300-word section of his own prose and an archive reaching back to 2017 ([deBoer](https://freddiedeboer.substack.com/p/i-wouldnt-say-pangram-is-broken-but), page opened).

**Evidence status.** Aggregates verified on opened pages. No flagged pre-2022 row has been identified in any of them. The newspaper study's link list was not located, and the opinion dataset's date range was not checked.

The newspaper study's window also runs eleven months past the bounty cutoff, and its appendix reports 5 of 4,344 articles flagged in 2022 alone, so all five may be 2022 pieces and ineligible by date. The notes do not settle that.

**Missing piece.** The identities of the flagged items dated 2021 or earlier, if any exist, which means downloading and filtering the opinion dataset or finding the link list. Whether the ICLR 2022 reviews were posted before 31 December 2021 was not checked on OpenReview.

**Cost.** Zero credits to inspect; 8–15 per candidate scanned.

**Main way it fails.** Flags from older versions have not survived on 4.1 in any traced case in the handoff or the notes. That is what the retraining loop predicts, since flagged human texts are fed back in. The review labels were also the lightest edit level, and Pangram 4 scored fully human reviews at 0.0% ([technical report, Table 28](https://arxiv.org/html/2607.27183v1), page opened).

### 5. Partial-repetition text just above the gzip floor

**What it is.** Extreme repetition is the only mechanism shown to produce a wholesale 4.1 flag on old human text: the Tao Lin poem scored 100% on 20,530 words with "Pangram 4.1" on the screenshot ([finder's post](https://x.com/cauliflwr_human/status/2121831946972172694), screenshot viewed via mirror; no shareable report link was found). The route is to test human texts whose repetition is partial, such as refrains, litanies, anaphora, list poems and permutational prose, with gzip between 0.25 and the organizer's stated natural floor of 0.37. The notes suggest dated sources (UbuWeb conceptual writing, other 2005–2010 Tao Lin web pieces on the Wayback Machine, liturgical litanies on Wikisource); none was scanned.

**Evidence status.** The poem's flag is verified from a screenshot. Its first 750 words have a gzip ratio of 0.04 per the rules text. Nothing shows a flag at any ratio above that, and the handoff records Gertrude Stein and other Tao Lin passages as human on 4.1.

**Missing piece.** Any 4.1 flag on a text with gzip of 0.25 or more. Nobody knows where between 0.04 and 0.25 the flag disappears.

**Cost.** About 8 credits per test. Four or five tests at stepped ratios, roughly 40 credits, would show whether the route is alive.

**Main way it fails.** Eligibility. The rule's lead sentence, "not unnaturally formulaic or repetitive", is broader than the gzip number, Pangram's decision is final, and the rules were rewritten once already for this exact pattern. A hit here could clear 0.25 and still be refused.

### 6. Spend the credits on the vendor's highest-rate prose classes

**What it is.** A targeted sweep of long, natural prose in the classes Pangram's own tables rank highest and public hunters have not exhausted. In rough order of support:

1. **Academic and formal expository prose that is absent from open corpora** (PDF-only, paywalled, house-style guidance). Academic writing is the highest mainstream prose domain on the 4.0 card at 0.019% of 62,971 ([Pangram 4 model card](https://www.pangram.com/research/model-card/pangram-4), page opened).
2. **Instructional prose written in full sentences.** How-to articles are 0.016% of 166,194 on the same card, the most flagged documents by count.
3. **Web text from 2020–2021**, which round one's pre-2020 cutoff excluded and the largest public genre sweep did not cover.
4. **Pre-2022 prose in the polished, signposted register LLMs later imitated**: marketing explainers, corporate thought-leadership, self-help, study guides. This is a researcher's hypothesis with no measurement behind it.
5. **Human translations and translated academic prose.** Also a hypothesis; the only support is that machine-translated academic text was about 8 times worse on 3.3 ([3.3 model card](https://www.pangram.com/research/model-card/pangram-3-3), page opened).
6. **Portuguese**, the highest language on the 4.1 card at 0.0157% ([4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1), page opened). The handoff already records eight clean Portuguese scans.

**Evidence status.** The rates are vendor figures on opened pages, and the domain table is 4.0 data; no per-domain table exists for 4.1. The document counts behind them (about 12 academic, 27 how-to, 6 Portuguese) are a researcher's back-calculation. No 4.1 flag has been documented in any of these classes.

**Missing piece.** A single 4.1 flag in any of them.

**Cost.** Eight credits per 750–800-word scan, so 2,330 credits buy about 290 scans. The handoff's starting balance of 3,000 equals the Individual plan's monthly allotment, and paid-plan credits refresh monthly ([credit page](https://www.pangram.com/knowledge-hub/what-is-an-ai-detection-credit), page opened), so the balance may refill each month while the subscription runs. That is my inference and is yours to confirm in the account. Free-plan scans would need a second account, which is your decision; Pangram's terms on that were not read.

**Main way it fails.** The base rate. Both the vendor and the Washington study put any-flag rates near 1 in 10,000 pages, and 75%+ coverage is rarer than a Mixed label. At that rate, 290 blind scans give under a 3% chance of seeing even one flagged document. If the balance does refill monthly through March, up to roughly 1,400 scans become possible, which is about a 13% chance of seeing one flagged document and a smaller chance of one at 75%. A funded agent run of **13,044 Pangram scans (about US$1,025)** against pre-2020 text ended with "both bounties are still unclaimed" ([Resetmaxxing](https://resetmaxxing.substack.com/p/002-it-took-2-million-words-to-fool), page opened but truncated at a paywall; [chart data](https://datawrapper.dwcdn.net/3gClg/4/dataset.csv), file inspected). On today's balance, class targeting would need to enrich the rate about a hundredfold to make this a good bet, and nothing documented shows any enrichment. Content-mill or spun pages from 2020–2021 also risk refusal under "produced by an algorithm"; that is the researcher's reading, not a Pangram statement.

### Routes to close

| Lead | Why it is closed | Evidence |
|---|---|---|
| NIST C082 and the whole petersmithai benchmark | Two contradictory 4.0 logs for the same texts one day apart (C082 reads 10% and 35% in one, 100% and 91% in the other); no texts, hashes or boundaries; no 4.1 data in any cycle; the handoff's 4.1 scan of the full NIST section was 100% human. The C084 and C085 follow-ups are also "grammar-corrected", so altered | File inspected ([repo](https://github.com/petersmithai/ai-detection-benchmark/tree/705576ecf461f141db07a8910ffb5a464b66bc18)) |
| Canonical literature | Moby-Dick: 138 sections, 108 of them 750+ words, all Human on 4.1; famous texts are release-gate tests (pre-4 claim) | File inspected ([repo](https://github.com/carterkalchik/moby-dick-pangram)) |
| African and Nigerian-style formal English | 97 Zimbabwean books, 7.4M words, model 4.1, every book 0.00% | Page opened ([demo page](https://tuhinjubcse.github.io/pangram-gptzero-books_zimb.html)) |
| Recipes, poems, press releases, horoscopes, boilerplate, content farms and about 100 other pre-2020 genres | 599 texts, none above 0% | Page opened via mirror ([hunter's post](https://x.com/emubrigadier/status/2121416671827304748)); version not stated, 4.1 by date |
| Pre-2022 abstracts and papers | 1,000 ASH abstracts from 2020–2021, all Human on 4.1 | File inspected ([repo](https://github.com/etperkey/artificial-ash)) |
| ESL student essays | 0 of 15,420 on 4.1 (vendor); mostly unpublished anyway | Page opened ([Pangram blog](https://www.pangram.com/blog/how-accurate-is-pangram-ai-detection-on-esl)) |
| Scripture, its human translations, genre fiction | NIV, a 1950 Shiva Purana translation and four pre-ChatGPT novels all 100% human with public report links; version not stated per item | Page opened ([Substack](https://thehumanaidetector.substack.com/p/revealing-my-pangram-database)) |
| Never-digitized print | 45 books, 2.88M words; the only flags were OCR-invented tables; pre-4.0 by date | Page opened ([VeryFinePrint](https://veryfineprint.substack.com/p/scanning-for-pangram-errors)) |
| Local or open-weight detector as a prefilter | Commercial Pangram 4 assigned no AI segment to any of the 1,593 pages the open Pangram checkpoint flagged | File inspected ([arXiv 2610.36631](https://arxiv.org/html/2610.36631v1)) |
| Same-author transfer from a flagged recent work | Wherever anyone checked an accused author's older work it came back human (Commonwealth winners back to 2012) | Page opened ([Pangram blog](https://www.pangram.com/blog/ai-is-writing-prize-winning-fiction)) |
| Screenshots of French classics, Bernanos at 63% | Libération found such screenshots showed very short samples or a look-alike site that is not Pangram; fabricated analyses circulated in the same dispute; the Bernanos claim is a reader comment | Page opened ([Next.ink](https://next.ink/257434/les-detecteurs-automatiques-de-textes-generes-par-ia-surfent-sur-le-doute/); [copy of Libération](https://irp.cdn-website.com/892a6557/files/uploaded/PangramEstIlVraimentFiable.pdf)) |
| 2018 fan fiction said to be flagged | The organizer's linked re-run shows 0% | Page opened ([report](https://www.pangram.com/history/818cdbc9-03c4-425d-809e-b79868cca58c)) |
| "70% AI" on a 2018–19 manuscript | Self-reported, below 75%, unpublished, no report | Page opened via mirror ([X](https://x.com/CalebWachter/status/2126137281849565691)) |
| "A book published 15 years ago" | No title, percentage, version or link | Aggregator page opened ([AGI Hunt](https://agihunt.info/en/p/1a22daa935bfe83072f4d4c9e20)) |
| The 1885 Bible translation "breakthrough" | Most likely against GPTZero, not Pangram; that is an inference, because the confirming paragraph is paywalled | Page opened, truncated ([Resetmaxxing](https://resetmaxxing.substack.com/p/002-it-took-2-million-words-to-fool)) |
| Springer chapter-abstract controls with high scores ("Chapters of Concern") | 6 of 500 control abstracts show 75%+ combined coverage, but every abstract is 660 words or fewer, the control DOIs checked are 2023–2024 volumes, and no model version is recorded | File inspected ([Zenodo](https://zenodo.org/records/24139661)) |
| Claims with no locatable source | A Dickens chapter at about 12% on 4.0, flagged chapters of Don Quixote and Moby-Dick, 24–69% on NeurIPS chairs' papers: each appeared only in a search summary with no URL | Secondhand; do not chase |

## Durable reference for later sessions

### Reading any public report without an account

The share page is `https://www.pangram.com/history/<uuid>`. The full record is served at **`https://web.pangram.com/api/history/<uuid>/`** ([example](https://web.pangram.com/api/history/6905d778-7b8c-446c-83a2-65012d4d4a11/)). For a public report it returns `prompt` (the full scanned text), `timestamp`, `is_public`, `source`, and a `response_payload` holding `version`, `word_count`, `fraction_ai`, `fraction_ai_assisted`, `fraction_human`, `prediction_short`, per-window labels and `confidence_policy_id` (for example "pangram-4.1-calibrated-accuracy-v2"). Private reports return HTTP 403. The endpoint returned HTTP 429 after roughly 30 requests in 40 seconds; one request every 5 seconds worked. Share pages carry a `noindex` tag, so search engines do not list them. The Wayback Machine does: this [CDX query](https://web.archive.org/cdx/search/cdx?url=pangram.com/history/&matchType=prefix&output=json&fl=original,timestamp,statuscode,length&from=20261019&filter=statuscode:200&filter=mimetype:text/html) lists captures since 19 October 2026.

The counts as recorded: 277 archived IDs, of which 256 are public and 21 private. By version label, 196 are 4.1, 47 are 4.0 and 13 carry other labels. Of the 196 on 4.1, 92 have 75%+ combined coverage and 27 of those are 750+ words: 17 post-2021 and 10 undated, the ten linked in the route 1 table. The full 27-row table and the dating method are in `/Users/talip/Desktop/pang/research_notes/Pangram 4.1 bounty strategies/per_document_score_datasets.md`, section 5. The saved JSON files are in a temporary scratch folder and will not survive cleanup.

### Free-plan limits and credit arithmetic

The Free plan gives **20 credits a day with no payment method**. One credit covers 100 words, rounded up, so the plan allows 2,000 words a day or two bounty-length scans. It requires an account and login, accepts text of at least 50 words, and includes the browser extension's text scanner, whose results can be shared by link ([free account page](https://www.pangram.com/knowledge-hub/what-do-i-get-with-a-free-account); [credit page](https://www.pangram.com/knowledge-hub/what-is-an-ai-detection-credit); page opened). Four cautions apply.

- You already hold an account with a paid-size balance, so using the Free plan means a second account. That is your decision, and Pangram's Terms of Service were not read.
- Both help pages were last reviewed on 24 July 2026, before Pangram 4, so confirm the live limit in the account.
- No page says which model the free plan serves. A free scan is only useful if the report shows 4.1.
- The announcement says the free trial "extends that to 300,000 words per month and $10 of API credits included for MCP use" ([X](https://x.com/max_spero_/status/2127543038021095860)), while the pricing page says the $10 API credit is "not included for trials" ([pricing](https://www.pangram.com/pricing)). The trial is a purchase flow that converts to US$20 a month after 7 days.

The dashboard accepts up to 18,725 words per scan. Pangram's word count differs from a whitespace count in the saved reports, usually by a few percent (1,232 against 1,198 in one) and once by 10% (824 against 750). That can push a passage over a 100-word billing step, and since the rules give no counting method, a submission should clear 750 words on both counts. The API selector `pangram-4` serves whichever minor version is current, so record the version shown on every scan ([API docs](https://docs.pangram.com/api-reference/models), page opened).

### Rule wording that differs from the handoff

The rules were read on the form itself and, through a mirror, in the organizer's X thread; the two match unless noted ([form](https://docs.google.com/forms/d/e/1FAIpQLSet3W5yqS8g93SpZ7qyvaaw2uOq3ihtFNl3TWu19DUCcNIsrA/viewform); [X requirements post](https://x.com/max_spero_/status/2127543035588403695)).

- **No model version is named.** Requirement 2 reads: "Pangram classifies the text as 75% or more AI-generated or AI-assisted (the sum of the AI-generated and AI-assisted percentages must be 75% or greater)." Neither "4.1" nor any other version appears in the rules, the form or the thread. Round one said "the latest version". Today 4.1 is the model in practice, not by rule. A model update before the deadline could change what qualifies, and the rules do not say whether Pangram would re-run a submission.
- **The repetition test is broader than gzip.** Requirement 5 reads: "The text is not unnaturally formulaic or repetitive. For the avoidance of doubt, we set a limit that the gzip compression ratio of a submission must be 0.25 or higher". The form also asks the submitter directly, "Is the text is repetitive or formulaic?". The organizer's in-scope samples "all landed between a gzip compression ratio of 0.4 and 0.6", and the lowest was a government document at 0.37.
- **"Pangram's decision on whether a submission is eligible is final."**
- **Requirement 3** says the text "as submitted was first published on or before December 31st, 2021 and is unmodified", with "credible proof, such as a Wayback Machine link, a scan of a never-digitized book, or other verifiable proof of publication".
- **Requirement 4** reads: "human-written, and not machine-generated, Google translated, or produced by an algorithm." Human translation is not excluded by this wording.
- **Process.** The form asks for "a link to the Pangram result page" and a word count, and gives no counting method. The thread adds "DM @max_spero_ on Twitter after submission". Entrants must be 18 or older and not subject to US sanctions, and the winner must provide tax information.
- **Prize.** Pangram funds US$2,500. The other US$1,600 is backers' pledges that "are their own", and only one US$500 pledge has been publicly re-affirmed ([Bluesky](https://bsky.app/profile/nition.bsky.social/post/3n3lgd5rj2c2i)).
- **Unanswered in public.** Whether non-English text is accepted and how its words are counted, and whether "unmodified" allows removing page headers and bibliographies ([language question](https://bsky.app/profile/ohwellokay.bsky.social/post/3n3mgkzvans22); [trimming question](https://bsky.app/profile/ghostynewt.bsky.social/post/3n3m6nfjrc22e)).

### Corpora other hunters have already exhausted

All results below are zero flags on pre-2022 human text unless stated.

| Corpus | Size | Model as stated | Evidence |
|---|---|---|---|
| Genre sweep: 285 African English texts, 99 short multi-genre, 51 recipes, 35 Arabic, 32 poems, 31 formulaic items, 30 textbooks, 36 content-farm and software-written items; the published genre list runs to about 100, including patents, SEC filings, Congressional Record, Federal Register, man pages, IRC logs, grant abstracts, horoscopes and scam emails | 599 pre-2020 texts, 164 of them 750+ words; US$180 | Not stated; 4.1 by date | Page opened via mirror ([results](https://x.com/emubrigadier/status/2121416671827304748); [genre list](https://x.com/emubrigadier/status/2122550478034915713)) |
| Agent-driven search of pre-2020 text; corpora not listed in the readable part | 13,044 scans, about US$1,025 | Not stated | Page opened, truncated; chart data inspected ([chart data](https://datawrapper.dwcdn.net/3gClg/4/dataset.csv)) |
| Moby-Dick, complete | 212,058 words, 138 sections | 4.1 on every row | File inspected ([scores](https://github.com/carterkalchik/moby-dick-pangram/blob/7b137cef8dd6dfc6e630a97b1c200b29ced70e01/data/mobydick_pg2701_scores.jsonl)) |
| ASH hematology abstracts, 2020 and 2021 | 1,000 abstracts, 19 of them 750+ words | 4.1 in every response | File inspected ([summary](https://github.com/etperkey/artificial-ash/blob/a285ad5b73c93aecaaa8c81a218a9b09720efa01/manifests/results_summary.csv)) |
| Zimbabwean books, 2001–2025 | 97 books, 7.4M words; 78 books dated 2021 or earlier | "model 4.1" | Page opened ([demo page](https://tuhinjubcse.github.io/pangram-gptzero-books_zimb.html)) |
| African and diaspora books, 2020–2026 | 90 books, 7.5M words; 29 dated 2020–2021 | "model 4.1" | Page opened ([demo page](https://tuhinjubcse.github.io/pangram-gptzero-90-books.html)) |
| FineWeb2 pages in 24 non-English languages | 9,794 pages crawled 2013–2021, 5,696 of them 750+ words | "Pangram 4"; may have been pre-filtered on Pangram labels | File inspected ([dataset](https://huggingface.co/datasets/rishanthrajendhran/IdeaShift-X)) |
| Common Crawl control pages, 2019–2021 | 20,100 pages, inputs capped at 750 words; 2 flagged AI or Mixed | "Pangram 4" | File inspected ([arXiv 2610.36631](https://arxiv.org/html/2610.36631v1)) |
| Out-of-print scanned books | 45 books, 2.88M words; OCR artefacts only | Not stated; pre-4.0 by date | Page opened ([VeryFinePrint](https://veryfineprint.substack.com/p/scanning-for-pangram-errors)) |
| Vendor red-team agent, 24 hours: literature, official and legal records, patents and filings, public minutes, engineering and incident records, medical reports, field notes, learner writing, interviews | Not stated | 4.0 | Page opened ([technical report §5.9.2](https://pangram-public.s3.us-east-1.amazonaws.com/pdf/pangram_4_technical_report.pdf)) |
| Mixed human texts: news, essays, PubMed, FineWeb, UN debate, learner corpora | 247 texts of at most 800 words | Not recorded; 4.0 by date | File inspected ([dataset](https://huggingface.co/datasets/wasitaigeneratedcom/ai-detector-benchmark-2026-09)) |
| Never-published pre-2020 essays | 500 | Not stated | Aggregator only; original posts not opened ([AGI Hunt](https://agihunt.info/en/e/1a1d2d6ad2854725c83009fece9)) |

## What was not checked, and what is yours to do

**Not checked by any researcher.**

- **X replies and quote-posts.** The 75 replies and 80 quote-posts under the announcement, and the replies under the deleted round-one post, were unreadable without a login. This is where round-two attempts, report links and organizer clarifications are most likely to be.
- **Reddit and Discord.** The search tool refuses reddit.com and no Reddit page was fetched; no Discord logs surfaced.
- **The paywalled paragraph of the Resetmaxxing post.** It would say which detector the 1885 Bible translation fooled and which corpora the 13,044 Pangram scans covered.
- **GitHub code search.** Searching file contents for `fraction_ai_assisted` or `pangram_version` needs a logged-in session. Repository search only matches names and READMEs, so result files in unlabelled repos could have been missed.
- **Smaller items.** The 157 report IDs linked from Hacker News; Wayback captures of reports from before 19 October; the phrack.org index; pages 2–5 of Pangram's research library; Pangram's Terms of Service, including any limit on multiple accounts; and whether a report's JSON stays available after its owner unshares it.

**Yours to take.** Nothing below was done, and none of it should be done by an agent without a separate request from you.

- **Logins:** X to read the replies, Substack for the paywalled paragraph, GitHub for code search, and your Pangram account to confirm the live balance, whether it refreshes monthly, and which model each scan reports.
- **Outreach:** contacting the Washington authors, asking the organizer for credits (he answered one hunter's request with "not gonna make a policy but you've been a day 1'er. DM me your email", per [Bluesky](https://bsky.app/profile/max.pangram.com/post/3n3l7i4a6k226)), applying for Pangram research credits, or asking another hunter for a report.
- **Purchases:** the 7-day trial, more credits, or API credit.
- **Submission:** the form entry and the follow-up DM.
- **Further report fetching.** A researcher made **277 anonymous GET requests** to `web.pangram.com` for public shared reports from this machine, with no cookies and no account, plus a handful of earlier probes. Pangram can see that traffic by IP address, like any visit to a share link. Writing this report added no requests to any Pangram host. Resolving more links extends that footprint, so it is your call.

## Conclusion

This hunt is limited by evidence, not by credits. The decisive artefact has been the same in every thread of the research: a 4.1 report, with its text, on a document that can be dated before 2022. Public data now offers a free way to read such reports when they surface and nine untraced ones to start from. The credits are worth most when held to confirm a traced passage on its own, since discovery by scanning costs about 8 credits for a chance near 1 in 10,000.

Two features of the contest matter as much as the detector. First, the judge is the vendor and the repetition clause is discretionary, so the only mechanism known to trip 4.1 wholesale is also the one most likely to be refused. Second, because the rules name no version, a qualifying report is a perishable asset: once found, the version, the report link and the exact bytes should be captured the same day, before a model update can change the result.
