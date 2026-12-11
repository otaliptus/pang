# Pangram false-positive bounty: current state, rules, history and public attempts

Research date: 2 December 2026. Read-only web research; nothing was submitted to any detector and nobody was contacted.

**How sources were read (applies to every citation below).**
- **X/Twitter:** x.com itself was NOT readable (direct fetch returned HTTP 402). Individual posts and self-threads were read through the public FxTwitter JSON mirror (`api.fxtwitter.com`), which returns the post text, timestamps, quoted post and attached images. I cite the canonical x.com URL. The mirror does not expose reply lists or quote-post lists, so **the 75 replies and 80 quote-posts under the announcement, and the replies under the (now deleted) original bounty post, could not be read**. xcancel (HTTP 451), nitter.net (bot wall), threadreaderapp and twitter-thread.com (no thread) all failed.
- **Bluesky:** read in full through the public AppView API (thread, replies, quote-posts, author feeds). The organizer cross-posted the whole announcement there, so replies and quotes on Bluesky were readable.
- **Google Form:** the public form page was opened and its embedded text parsed (read only, nothing entered).
- **Pangram shared reports:** only the static page metadata is readable without a browser session (title + "Pangram finds that N% of this document is AI-generated"). Model version, word count and the AI-assisted figure are rendered client-side and were not readable, except where a screenshot was attached to a post.
- Labels used: **[page opened]** = I read the page/post/image itself; **[secondhand]** = known only from a search snippet or from someone else's description.
- Items already in the private handoff (Fusion 360/4.0 report, sentientsystems, pangrambot-verdicts, alphaXiv, GPTZero set, pro-se study, sagerock, Visokay et al., Pango, Vargas Llosa, IETF email, lhallee, WildAI, NIST C082) are not repeated.

---

## 1. Is the bounty still open? Has anyone claimed it? What are the exact current rules?

### Takeaway
As of 2 December 2026 the bounty is open: the submission form is live, the organizer's X and Bluesky timelines show no winner or rule change since the 30 November announcement, and the round-one finder publicly says they receive Pangram's US$2,500 only if nobody submits a valid entry by 31 March 2027. The published rules match the user's understanding with one important exception: **the rules never name a model version ("4.1" does not appear anywhere in the rules or the form)**; they say only "Pangram classifies the text as…".

### Cited Findings

**Status**
- The announcement was posted 30 Nov 2026 23:19:21 UTC (3,024 likes, 75 replies, 80 quotes at fetch time). [page opened via mirror] — [X announcement](https://x.com/max_spero_/status/2127543031503179814)
- The Google Form "Pangram False Positive Bounty Submission" was open and accepting input when fetched on 2 Dec 2026 (no "no longer accepting responses" text). [page opened] — [Form](https://docs.google.com/forms/d/e/1FAIpQLSet3W5yqS8g93SpZ7qyvaaw2uOq3ihtFNl3TWu19DUCcNIsrA/viewform); short link given in the thread: [forms.gle](https://forms.gle/hi6MZ99J38Rb37mo7) via [X "HOW TO SUBMIT" post](https://x.com/max_spero_/status/2127544605856141770)
- Organizer on Bluesky, 1 Dec 02:27 UTC: "The bounty is live until March 31st, 2027. If no valid submissions are received by then, Pangram's full $2,500 bounty will be granted to @cauliflower.bsky.social." [page opened] — [Bluesky](https://bsky.app/profile/max.pangram.com/post/3n3l73ygysc25)
- Round-one finder, 1 Dec 04:00 UTC: "to be clear, this is a limited-time offer. deadline is March 31st next year / i will be receiving the Pangram-offered portion of the bounty if there isn't a valid submission before then". [page opened via mirror] — [X](https://x.com/cauliflwr_human/status/2127613896286728221)
- Original sponsor, 1 Dec 04:36 UTC: "I'll pay out my original $500 USD offer to any submission that passes this." [page opened] — [Bluesky](https://bsky.app/profile/nition.bsky.social/post/3n3lgd5rj2c2i)
- The organizer's most recent posts I could read (X: up to 2 Dec 03:36 UTC; Bluesky: up to 1 Dec 07:10 UTC) contain no winner announcement, no rule amendment and no new prize figure. A Bluesky quote-post dated 2 Dec 10:03 UTC still describes the bounty as available. [page opened] — [organizer X timeline, latest post seen](https://x.com/max_spero_/status/2127970164801188198); [Bluesky quote-post](https://bsky.app/profile/richvn.bsky.social/post/3n3oj2j6h3k26)

**Exact rules text (identical on the form and in the X thread unless noted)** [page opened] — [Form](https://docs.google.com/forms/d/e/1FAIpQLSet3W5yqS8g93SpZ7qyvaaw2uOq3ihtFNl3TWu19DUCcNIsrA/viewform); [X "SUBMISSION REQUIREMENTS"](https://x.com/max_spero_/status/2127543035588403695); [X "CONTEST RULES"](https://x.com/max_spero_/status/2127543791376609415)

Submission requirements, verbatim:
1. "The text is at least 750 consecutive words."
2. "Pangram classifies the text as 75% or more AI-generated or AI-assisted (the sum of the AI-generated and AI-assisted percentages must be 75% or greater)."
3. "The text as submitted was first published on or before December 31st, 2021 and is unmodified. Credible proof, such as a Wayback Machine link, a scan of a never-digitized book, or other verifiable proof of publication, exists."
4. "The text is human-written, and not machine-generated, Google translated, or produced by an algorithm."
5. "The text is not unnaturally formulaic or repetitive. For the avoidance of doubt, we set a limit that the gzip compression ratio of a submission must be 0.25 or higher (compression ratio defined as gzip.compress on Python 3.15, compressed size divided by original size of the UTF-8 text). A sample of tested poems, recipes, and a series of prose samples that would be considered in-scope all landed between a gzip compression ratio of 0.4 and 0.6. The lowest was a government document at 0.37. The first 750 words of Tao Lin's poem had a compression ratio of 0.04."

Contest rules, verbatim from the form:
- "You confirm that the text was published by a human author on or before December 31, 2021, that you've accurately represented its source, and that you're not aware of any reason you can't share it with us for evaluation. You don't need to be the author." (The X version is shorter: "…and that you're allowed to share it with us for evaluation.")
- "Pangram doesn't train on or sell user submissions. We won't sell, share, or use submissions to train our models."
- "The first eligible submission, by form timestamp, wins."
- "Pangram's decision on whether a submission is eligible is final."
- "Pangram is funding $2,500 of this bounty. Independent backers have pledged an additional $1,600. Pangram will notify them of a winning submission, but their pledges are their own and Pangram is not responsible for paying them."
- "If the bounty remains unclaimed by the end of the contest, Pangram will pay out its full $2,500 to Cauliflower."
- "Open worldwide to individuals 18 or older (or the age of majority where they live), except where prohibited by law. Residents of countries or regions subject to U.S. sanctions are not eligible. Pangram employees, contractors, and their immediate family members are not eligible."
- "Submissions must be received by March 31st, 2027 (anywhere on Earth time)."
- "The winner must provide tax information before payment, and is responsible for any taxes owed. Pangram will pay within 30 days of confirming a winner."
- "By entering, you agree that if you win, Pangram may publicly identify you by your name or handle as the winner, without additional compensation. If you'd prefer not to be named, let us know on the form."
- How to submit: fill the form, then "DM @max_spero_ on Twitter after submission" (Bluesky version: "DM me after you submit, to make sure I see it!"). — [X](https://x.com/max_spero_/status/2127544605856141770); [Bluesky](https://bsky.app/profile/max.pangram.com/post/3n3l6zexemc25)

**Form questions (all required unless marked)** [page opened] — [Form](https://docs.google.com/forms/d/e/1FAIpQLSet3W5yqS8g93SpZ7qyvaaw2uOq3ihtFNl3TWu19DUCcNIsrA/viewform)
- "I have a text that I believe is eligible for Pangram's false positive bounty" (Yes/No)
- "Is the text is at least 750 consecutive words?" (Yes/No); "How many words?" (free text)
- "Does Pangram classify the text as 75% or more AI-generated or AI-assisted? The sum of the AI-generated and AI-assisted percentages must be 75% or greater." (Yes/No)
- "Please share a link to the Pangram result page."
- "Was the text first published on or before December 31st, 2021 and submitted unmodified?" (Yes/No)
- "Please share a link to the Wayback machine or other proof of publication date."
- "Is the text human-written (for example, not machine-generated, machine translated, or produced by an algorithm)?" (Yes/No)
- "Is the text is repetitive or formulaic?" (Yes/No)
- Acceptance of rules, age 18+, not subject to US sanctions, accurate representation of source (Yes/No)
- Naming consent ("I agree" / "I prefer not to be named")
- Optional: X handle; "Is there anything else you would like to share?"

**Other rule-relevant facts**
- The rules say only "Pangram classifies the text…"; a search of the form's rule text and of every post in the X and Bluesky threads finds no "4.1", "4.0" or other version number. — [Form](https://docs.google.com/forms/d/e/1FAIpQLSet3W5yqS8g93SpZ7qyvaaw2uOq3ihtFNl3TWu19DUCcNIsrA/viewform); [X thread](https://x.com/max_spero_/status/2127543035588403695)
- The original (round-one) bounty specified "the latest version of @pangram". — [archived original text](https://pastebin.com/NDBf0GPT)
- "HOW TO USE PANGRAM: Pangram allows you to check up to 2,000 words per day for free, and our free trial extends that to 300,000 words per month and $10 of API credits included for MCP use." — [X](https://x.com/max_spero_/status/2127543038021095860)
- The organizer disclosed that Claude helped write some of the rules ("Shoutout to Claude for helping write the some of the rules. Mission statement and everything else is authored by me"), and posted a screenshot of Pangram 4.1 scoring the 741-word announcement text as "Mixed", 20% AI / 80% human. [post opened via mirror; screenshot viewed] — [X](https://x.com/max_spero_/status/2127545361099264460)
- Two procedural questions asked publicly on Bluesky had received no visible answer at fetch time: (a) "Are there any restrictions on the language of the text? A preferred method of deriving a word count for an unsegmented language?"; (b) "By 'unmodified,' should we still do things like remove bibliographies, page headers, etc so we submit just the prose?" [page opened] — [language question](https://bsky.app/profile/ohwellokay.bsky.social/post/3n3mgkzvans22); ["unmodified" question](https://bsky.app/profile/ghostynewt.bsky.social/post/3n3m6nfjrc22e)
- Asked for extra scanning credits by a hunter, the organizer replied "not gonna make a policy but you've been a day 1'er. DM me your email"; another hunter asked about a "fellowship program" for tokens with no visible reply. Separately, Pangram offers research credits by application. [page opened] — [Bluesky reply](https://bsky.app/profile/max.pangram.com/post/3n3l7i4a6k226); [hunter's request](https://bsky.app/profile/ghostynewt.bsky.social/post/3n3m6ucku5s2e); [research credits link](https://bsky.app/profile/max.pangram.com/post/3myuz3tupq726)

### Inferences
- "First eligible submission by form timestamp" plus "Pangram's decision is final" means a competing earlier form entry would not be publicly visible; absence of a public winner post is good but not conclusive evidence that no qualifying entry is already in the queue.
- Because no version is named, the operative model is whatever the shared "Pangram result page" shows. A model update before 31 March 2027 could change which passages qualify; a report link captured under 4.1 would presumably still display 4.1, but the rules do not say whether Pangram would re-run a submission on a newer model. Treat "4.1" as today's de facto model, not as a written rule.
- The US$1,600 of backer money is not guaranteed by Pangram ("their pledges are their own"). Nition's US$500 is publicly re-affirmed; the remaining ~US$1,100 rests on pledges I could not individually verify (Nition mentioned "$300 + $100 + $100" from others on 13 Nov, which leaves about US$600 unattributed).
- The fallback clause creates no conflict for Pangram's own money (it is paid out either way) but means the round-one finder benefits financially if no one wins.
- The rules give no method for counting words (Pangram's "words scanned" figure vs a local count) and no language restriction; the form simply asks "How many words?".

### Gaps
- I could not read replies or quote-posts under the X announcement, so any clarification the organizer gave there (version, language, word counting, front-matter trimming) is unknown.
- No public list of submissions received exists; whether any form entries have been made is unknown.
- I found no rules page on pangram.com; the form and the social threads appear to be the only publication of the rules. A `site:pangram.com bounty` search returned nothing relevant.

---

## 2. History: the earlier round, the Tao Lin winner, why it was flagged, and what changed

### Takeaway
Round one was a private US$500 offer by an unaffiliated X user (Nition) posted 27/28 October 2026 for pre-2020 text; the Pangram CEO matched it five-fold on 13 November and others added pledges. On 15 November a user (cauliflwr_human) submitted Tao Lin's 2006 whale poem, which Pangram 4.1 scored 100% AI on 20,530 words; the finder declined the payout, Pangram "granted the prize" but rolled it into a Pangram-run second round with a gzip rule, a later date cutoff (31 Dec 2021 instead of pre-2020) and AI-assisted coverage now counting toward the 75%.

### Cited Findings

**Round-one rules (original post deleted; text preserved by its author)** [page opened] — [pastebin copy](https://pastebin.com/NDBf0GPT), linked from [Nition's post](https://x.com/Nition/status/2122520393680646436)
- "I'm offering a USD$500 reward to the first person who can present pre-2020 human-written text that the latest version of @pangram flags as AI." Requirements: "1. At least 750 consecutive words. 2. Pangram flags it as 75% or more AI generated. 3. You provide proof that the text was first written in 2019 or earlier and is unmodified. 4. The text was ostensibly human written. This requirement only exists to avoid trick answers like output from GPT-2, machine translation, markov chains, the same word 500 times etc."
- Acceptable proof examples: a Wayback capture before 2020; a paper on a third-party site with a pre-2020 date, accessible through the same site; a book chapter from an edition with a known pre-2020 date that the judge can access.
- On the 75%/750 threshold: "At very low word counts Pangram IS somewhat unreliable, and with a monetary incentive I can imagine someone scanning every book on Project Gutenberg just to find one paragraph that's falsely flagged as AI… So I've set the bar somewhere in the middle."
- On famous-book claims: "'I heard even chapters of Don Quixote and Moby-Dick get fully flagged as AI!' Tell me which chapter and win $500."
- Sponsor states no affiliation with Pangram; submissions were replies to the post; verdicts were to be given publicly.
- Date discrepancy: the organizer dates the original post to "October 28th, 2026"; the post ID decodes to 27 Oct 2026 19:39 UTC (snowflake timestamp; the post itself now returns "not found" on the mirror). — [X announcement](https://x.com/max_spero_/status/2127543031503179814); [original post URL, deleted](https://x.com/Nition/status/2115166531462259163)

**Prize growth**
- 13 Nov 03:36 UTC, organizer: "As far as I know, this prize still hasn't been claimed yet"; 06:50 UTC: "In fact, I like this prize. I'll match it 5x with my own money. If anyone can claim it, they'll get $3k". [page opened via mirror] — [X](https://x.com/max_spero_/status/2121133488497639448)
- 13 Nov 09:25 UTC, Nition: "My Pangram false positive bounty is now up to USD$3500 (others have also pledged $300 + $100 + $100)." [page opened via mirror] — [X](https://x.com/Nition/status/2121172500461871560)
- Final total stated as US$4,100. — [X announcement](https://x.com/max_spero_/status/2127543031503179814)

**The winning submission**
- 15 Nov 2026 05:05 UTC, finder's reply to the bounty post: "from 2006, earliest archive is 2013 / somehow i don't think you're going to count this one though", with a Wayback link to a 2013 capture of a 9 April 2006 page. [page opened via mirror] — [X](https://x.com/cauliflwr_human/status/2121831946972172694); [Wayback capture cited](https://web.archive.org/web/20130214022548/https://www.terry.ubc.ca/2006/04/09/i-went-fishing-with-my-family-when-i-was-five-2/)
- Attached screenshot [viewed]: Pangram result titled "when i was five i went", scanned "Nov 15, 2026 11:27 AM", "20,530 words", headline "AI Generated", "Pangram 4.1", "We believe that this entire text is AI", "100% of this text is AI"; every visible line ("the next night we ate whale") highlighted. A second screenshot shows the poem's opening. No AI-assisted figure is displayed and no shareable report URL was posted. — [X](https://x.com/cauliflwr_human/status/2121831946972172694)
- Naming: the organizer titles it "i went fishing with my family when i was five" (matching the archived URL slug); the poet's own post titles it "when i was five i went fishing with my family" and calls it "My whale poem from 2006". — [X announcement](https://x.com/max_spero_/status/2127543031503179814); [poet's post](https://x.com/tao_lin/status/2122134247788146818)
- The poet added: "The length varies. In some variations of the poem, they ate whale for 10,000 nights." — [X](https://x.com/tao_lin/status/2122140189732798865)

**What Pangram said about it**
- 15 Nov 18:23 UTC, organizer: "I regret to inform you all that we have found our first long false positive from 2006 / it's a poem where the same 6 words are repeated four thousand times" (13,459 likes). 16 Nov: "it's human-written in case there was any shred of a doubt". [page opened via mirror] — [X](https://x.com/max_spero_/status/2122032840204226687)
- Announcement wording: "With those four thousand lines included, the poem was incorrectly classified by Pangram as 100% AI." — [X announcement](https://x.com/max_spero_/status/2127543031503179814)
- Rules text: "The first 750 words of Tao Lin's poem had a compression ratio of 0.04." — [X](https://x.com/max_spero_/status/2127543035588403695)
- I found no technical explanation from Pangram of *why* the model flags extreme repetition; the only stated reasoning is descriptive (the repetition itself) plus the new "unnaturally formulaic or repetitive" exclusion.

**Resolution of round one**
- 17 Nov 01:22 UTC, Nition: the finder "did not expect to win: It clearly violates the spirit of my rule #4, but could be interpreted in a way that technically passes. I paid out a $100 USD bonus prize… My poll is clearly going to end as 'don't pay'… Pangram themselves have offered to take over my challenge and host+manage it themselves with a more careful rule 4 and I've accepted. I will pledge my $500 towards any winner found. I will be taking down my initial bounty post". [page opened via mirror] — [X](https://x.com/Nition/status/2122500484007395664)
- 17 Nov 01:44 UTC, organizer: "We have granted the prize to @cauliflwr_human, who elects to defer winnings towards the next false positive to be found under a modified rule set." [page opened via mirror] — [X](https://x.com/max_spero_/status/2122506119033852202)
- Finder, 1 Dec: "i was fine with the bounty being indefinite, but Max very much see sees it as my money and doesn't want to hold onto it forever… after another four months i think the point of the bounty would have been proven anyway". — [X](https://x.com/cauliflwr_human/status/2127613899038212280)
- Nition's retrospective (26 Nov): ran "for 3 weeks… It got up to a $4100 bounty as others pitched in and over 500k views, but the only thing anyone could find was a poem that repeats its final line 4000 times." — [Bluesky](https://bsky.app/profile/nition.bsky.social/post/3n3732xkguk2s)

**Rule changes from round one to round two** (comparison of the two rule texts) — [round one](https://pastebin.com/NDBf0GPT); [round two](https://docs.google.com/forms/d/e/1FAIpQLSet3W5yqS8g93SpZ7qyvaaw2uOq3ihtFNl3TWu19DUCcNIsrA/viewform)
- Date cutoff: "first written in 2019 or earlier" → "first published on or before December 31st, 2021".
- Score: "75% or more AI generated" → sum of AI-generated and AI-assisted ≥ 75%.
- Repetition: informal "the same word 500 times etc." → explicit gzip ratio ≥ 0.25 (Python 3.15 `gzip.compress`, UTF-8).
- Judge and channel: sponsor judging public replies → Pangram judging private Google Form entries, decision final.
- Duration: "As long as this post is up" → deadline 31 March 2027 AoE with a fallback payout to the round-one finder.
- "written" → "published": the round-two text requires publication; a Bluesky critic objected that this excludes provably old but unpublished writing. — [Bluesky](https://bsky.app/profile/faerychurch.bsky.social/post/3n3mzlk6ok22a)

### Inferences
- The round-one winner was found by deliberately seeking extreme repetition, not by broad scanning; the finder's own comment ("i don't think you're going to count this one") shows it was offered as an edge case. Round two's gzip floor of 0.25 sits well below the organizer's stated natural range (0.37–0.6), so it excludes only extreme repetition, not ordinary formulaic prose.
- The whole poem was scored (20,530 words); nobody has publicly shown what a 750-word excerpt of it scores, though it would fail the gzip rule regardless.
- Moving the cutoff from end-2019 to end-2021 adds two years of eligible text (2020–2021), a period that includes early GPT-3-era machine text; requirement 4 ("not machine-generated… or produced by an algorithm") is the guard against that.

### Gaps
- The poll Nition mentions, his individual public verdicts on round-one submissions, and all other round-one submissions were replies to a post that is now deleted and were not readable.
- No shareable Pangram report URL for the poem was found (screenshot only), so the AI-assisted percentage for it is unknown.
- Identities of the other pledgers and whether their pledges carry over are not documented beyond the aggregate "$1,600".

---

## 3. Catalogue of public attempts, near-misses and partial flags

### Takeaway
Outside the leads already recorded in the handoff (which are not repeated here), I found **no public report of old (pre-2022) human text of 750+ words with any non-zero Pangram 4.1 score other than the Tao Lin poem**. Every large public sweep on 4.1 that I could open (599 mixed-genre texts, all of Moby-Dick, 1,000 medical abstracts from 2020–21, about 8 million words of pre-2022 African books) reports exactly zero; the non-zero cases are short, recent (2026), deliberately LLM-styled, AI-edited, OCR-corrupted, or unverifiable anecdotes.

### Cited Findings

**A. Positive flags on genuinely old text**

| # | Text (author-neutral) | Genre / language | Text date | Words | Model as stated | AI-gen % | AI-assisted % | Public report | Why it fails round two | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | Conceptual poem repeating one six-word line ~4,000 times | Poetry / English | 2006 (earliest archive 2013) | 20,530 | "Pangram 4.1" (screenshot) | 100 | not shown | none (screenshot only) | gzip 0.04 on first 750 words; "unnaturally repetitive" | [page opened via mirror; screenshot viewed] — [X](https://x.com/cauliflwr_human/status/2121831946972172694) |
| A2 | Fan fiction written in 2018; "sentences" flagged "with 'high confidence'" | Fiction / English | 2018 (self-reported) | not stated | not stated for the original flag | not stated | not stated | organizer's re-run: [report](https://www.pangram.com/history/818cdbc9-03c4-425d-809e-b79868cca58c) shows "0% of this document is AI-generated" | The organizer's linked report shows 0%; original flag was sentence-level; versions of both the original scan and the linked report are not visible to me (the organizer attributes the improvement to 4.1) | [page opened] — organizer reply 20 Oct 2026: "this should be improved in our latest 4.1 model. Apologies about the false positive!" [Bluesky](https://bsky.app/profile/max.pangram.com/post/3mydkaoh6hk2e) |
| A3 | "Segment of a manuscript I wrote 7-8 years ago" | Unpublished manuscript / English | c. 2018–19 (self-reported) | not stated | not stated | "70% AI" (self-reported) | not stated | none | Below 75%; unpublished so no dated proof; no report; unverifiable | [page opened via mirror] — [X, 27 Nov 2026](https://x.com/CalebWachter/status/2126137281849565691) |
| A4 | First chapter of a Dickens novel, "about 1,000 words", said to score "around 12% AI on Pangram 4.0 because of one 120-word false positive", attributed to the organizer | Classic fiction / English | 1859 | ~1,000 | "4.0" | ~12 | not stated | none found | 4.0 not 4.1; 12% | **[secondhand — appeared only in a search-engine result summary; source not identified; no match in any post or thread I saved]** — no verifiable URL |

- Sponsor's summary of round one: "There are a few other known false positives but they're all short and the % marked as AI is usually low. You're correct that the poem was the only long false positive." and "No-one could find anything of sufficient length that even came up 20% AI (aside from the poem…)". [page opened] — [Bluesky 27 Nov](https://bsky.app/profile/nition.bsky.social/post/3n3bkgnm7y22n); [Bluesky 26 Nov](https://bsky.app/profile/nition.bsky.social/post/3n3737quhzs2s)

**B. Large null results on old text (all zero)**

| # | Corpus | Size | Model as stated | Result | Evidence |
|---|---|---|---|---|---|
| B1 | Bounty hunter's sweep of pre-2020 texts: 285 African English (news, essays, fiction, forums; 14 countries, 45 sites), 99 short multi-genre (legal, science, tech, government, chat), 51 recipes, 35 Arabic, 32 poetry, 31 formulaic (press releases, horoscopes, listings), 30 textbooks/academic books, 18 content-farm articles and cover-letter samples, 18 "software-written: bot news, SCIgen, SEO, templates" | 599 texts; "564 English, 35 Arabic. 164 samples of 750+ words; the rest mostly 100–500"; cost "$180" | not stated (run c. 13 Nov 2026) | "not only NONE of the texts scored more than 75% AI, none of them scored more then 0% AI" | [page opened via mirror; table image viewed] — [X, 14 Nov](https://x.com/emubrigadier/status/2121416671827304748) |
| B2 | Complete text of a 19th-century whaling novel (Project Gutenberg #2701), 138 natural sections | 212,058 words; 460 internal windows | "`pangram-4` bulk API (model version `4.1`)", run 27 Nov 2026 | "Sections flagged as AI or Mixed: 0 / 138"; "highest window score: 1.47 × 10⁻¹¹"; per-section data with text published. I checked the repo's summary CSV: 138 rows, 212,058 words, `pangram_version` 4.1 on every row, every prediction "Human", max `fraction_ai` 2.8 × 10⁻¹⁵, max `fraction_ai_assisted` 2.5 × 10⁻¹⁶; 108 sections are 750+ words. The repo is self-published and states it was made with an LLM; the scores are the repo author's API output, not independently re-run | [README and summary CSV opened] — [GitHub](https://github.com/carterkalchik/moby-dick-pangram); [summary CSV](https://github.com/carterkalchik/moby-dick-pangram/blob/HEAD/data/mobydick_pg2701_summary.csv) |
| B3 | Random samples of 500 hematology meeting abstracts per year | 1,000 abstracts for 2020–2021 (2,500 total, 1.43M words) | "pangram-4.1" | 2020: 0 AI, 0 mixed of 500; 2021: 0 AI, 0 mixed of 500 (vs 8/500 in 2023, 38/500 in 2024, 168/500 in 2025) | [page opened] — [GitHub README](https://github.com/etperkey/artificial-ash); [results_summary.csv](https://github.com/etperkey/artificial-ash/blob/HEAD/manifests/results_summary.csv) |
| B4 | 97 Zimbabwean books, 2001–2025 | 7,412,981 words; 3,607 passages (78 books / ~5.9M words are dated 2021 or earlier, per my tally of the page's embedded per-book data) | "model 4.1" | "Neither flagged any text as AI-written or AI-assisted"; every book 0.00% | [page opened] — [demo page](https://tuhinjubcse.github.io/pangram-gptzero-books_zimb.html); context in [Substack post, 17 Nov](https://tuhinchakrabarty.substack.com/p/are-ai-detectors-really-racist-or) |
| B5 | 90 books by African and diaspora authors, 2020–2026 | 7,493,147 words; 2,484 passages (29 books dated 2020–2021, all 0 in the embedded data) | "model 4.1" | Only one book ≥1%: a 2025 title at 1.35% (8 segments); all pre-2022 titles 0 | [page opened] — [demo page](https://tuhinjubcse.github.io/pangram-gptzero-90-books.html) |
| B6 | Two short stories by a prize-winning author, 2018 and 2021 | not stated | not stated | "flagged as 100% human" | [page opened] — [Substack](https://tuhinchakrabarty.substack.com/p/are-ai-detectors-really-racist-or) |
| B7 | 45 out-of-print books and magazines bought second-hand, disbound, scanned, OCR'd | 2,883,616 words; 8,029 segments | not stated (post dated 15 Jul 2026) | "three 'AI assisted' segments and one 'AI segment'"; "all of the 'AI' grades that Pangram gave came from Mistral hallucinations" (OCR-invented tables), i.e. not human text. Also "a large number" of pre-ChatGPT web-serial stories: no detections. Caveat: a commenter on the post disputes the "never digitized" premise, saying several of the magazine issues are on archive.org ("Your claim that the 45 works were never scanned and are not available in any database is largely false.") | [page opened] — [Substack](https://veryfineprint.substack.com/p/scanning-for-pangram-errors); cited by the organizer on [Bluesky](https://bsky.app/profile/max.pangram.com/post/3n3locdax5k2a) |
| B8 | A political scientist's entire publication list, pre- and post-2022, uploaded as PDFs (incl. Korean) | "half of monthly credits"; one screenshot: a 2020 journal article, 4,769 words | "Pangram 4.1" (screenshot) | "I haven't had false positives"; screenshot shows "Human Written… 100%" | [page opened via mirror; screenshot viewed] — [X, 27 Nov](https://x.com/sysilviakim/status/2126406474087960991) |
| B9 | "40 unpublished master's theses all written by ESL speakers and over 4000 words in length" | 40 | not stated | "zero Pangram false positives" | **[secondhand — described in a Bluesky reply; study not opened]** — [Bluesky](https://bsky.app/profile/faerychurch.bsky.social/post/3n3l7zgid6k2a) |

**C. Flags on recent, short, deliberate or AI-touched text (none eligible; listed to show what does trigger the model)**

| # | Text | Date | Words | Model as stated | Result | Report | Why ineligible | Evidence |
|---|---|---|---|---|---|---|---|---|
| C1 | One paragraph (headed with a well-known essayist's name) from a 2026 Substack post of writer "scouting reports" | 2026 (per commenters; not independently dated) | 308 | "4.1" per the commenter | "100% AI-written"; report metadata: "100% of this document is AI-generated" | [report](https://www.pangram.com/history/4c8f997c-dd15-4548-a009-850173d2c674?ucc=DWOeVmdiRmQ) | 2026 text; under 750 words; the commenter reportedly says this author is the one person they know of who can consistently get false ratings (paraphrase from the fetch summary, not a verbatim quote) | [market page opened; report metadata opened] — [Manifold](https://manifold.markets/spiderduckpig/does-pangram-make-egregious-errors) |
| C2 | The same post as a whole (~5,000 words) | 2026 | ~5,000 | not stated | Two shared reports with the same title show 28% and 0% AI-generated; a commenter says the assessment "changed" | [28%](https://www.pangram.com/history/9519e6db-3e5d-4ccd-92e7-cb2c665f5ed8?ucc=se7nNb4zsjR); [0%](https://www.pangram.com/history/2a8caac1-1eeb-4b9a-8edc-98112671832e) | 2026 text; below 75% | [report metadata opened] — [Manifold](https://manifold.markets/spiderduckpig/does-pangram-make-egregious-errors) |
| C3 | Workplace meeting note with a three-item list; flipped from "100% Human" to "100% AI Generated" after adding "to ensure consistency."; a second user got 100% AI for both versions | Sep 2026 | ~60 (my estimate from the summary) | not stated | 100% AI-generated | [1](https://www.pangram.com/history/eb7906b8-2f4b-49c1-b56b-b54338fb54c4?ucc=gwyEINHxcAC), [2](https://www.pangram.com/history/e89169f7-e59e-43d4-aaac-94ef0379dfc9?ucc=gwyEINHxcAC) | 2026 text; far under 750 words | [page opened; report metadata opened] — [LessWrong shortform](https://www.lesswrong.com/posts/CRYqGwXY2repYbpco/matthew-yotko-s-shortform) |
| C4 | Short reflective comment about a university event | Sep 2026 | not stated | not stated | "100 percent AI generated" | [report](https://www.pangram.com/history/d6e20253-45c5-428e-87a4-29a7d917538d?ucc=TvGdJTxLZuf) | 2026; short | same source |
| C5 | Author's own ~5,000-word fiction, heavily AI-edited by her own account | 2026 | ~5,000 | "4.0" | "about 30% of the passages in it AI-Generated"; nine single sentences she says had no AI input were each called 100% AI | none | AI-assisted by admission; 2026; 4.0 | [comments opened via GreaterWrong; post body unavailable] — [LessWrong](https://www.lesswrong.com/posts/qEjSaKxxLrpeHfiZG/we-underestimate-the-weaknesses-of-pangram) |
| C6 | Text hand-written to imitate LLM style; organizer: "wrote this by hand and it was classified as AI through three different iterations of Pangram models" | Jul 2026 | short post | "three different iterations" | classified AI | none | 2026; deliberate imitation | [page opened via mirror] — [X](https://x.com/max_spero_/status/2121852651457716575) |
| C7 | "100% human-written text… baited… with the word 'delve', multiple examples, two em-dashes"; organizer: "doable, I've done this too" | Dec 2026 | not stated | not stated | "false positive report" | none | 2026; deliberate | [page opened] — [Bluesky](https://bsky.app/profile/max.pangram.com/post/3n3lofklcuc2a) |
| C8 | A poet's deliberately "GPTese" poem (first part of a three-part prose poem; the other two parts did not fool it) | 2026 | "low confidence" length | not stated | flagged | none | 2026; deliberate; short | [page opened] — [Bluesky](https://bsky.app/profile/faerychurch.bsky.social/post/3n3l3nvntrs2a) |
| C9 | The bounty rules text itself (Claude helped draft) | 30 Nov 2026 | 741 | "Pangram 4.1" (screenshot) | "Mixed", AI 20% / Human 80%, "Estimated range 15–25%" | none | Not human-only | [screenshot viewed] — [X](https://x.com/max_spero_/status/2127545361099264460) |
| C10 | A "personal diary" said to be flagged; critics note no text, process or report link was shared | Aug/Sep 2026 | not stated | not stated | not stated | none | No evidence shared | **[secondhand — aggregator page opened; original posts not opened]** — [Digg](https://digg.com/tech/vupsta27) |

**D. Hunters who announced intent but no result**
- "I have a bunch of old academic writing but am on pace to run out of the $20/month individual plan". [page opened] — [Bluesky](https://bsky.app/profile/ghostynewt.bsky.social/post/3n3m6ucku5s2e)
- "Your false positive rate is so low. I need to check so many texts." [page opened, quoted in organizer's reply] — [Bluesky](https://bsky.app/profile/max.pangram.com/post/3n3l7i4a6k226)

**E. Discussion venues checked**
- Hacker News (Algolia search, 17 Oct–2 Dec 2026): several comments cite the bounty as evidence of reliability; none reports an attempt with a result. One story submission of the "first long false positive" post got 3 points and no comments. — [HN comment](https://news.ycombinator.com/item?id=50621044); [HN comment](https://news.ycombinator.com/item?id=50706474); [HN story](https://news.ycombinator.com/item?id=50523813)
- A separate HN launch comment (23 Nov) from a different detector says "if you find a false positive, we'll pay you up to $1000" — this is a competitor's offer, not Pangram's. — [HN comment](https://news.ycombinator.com/item?id=50617091)
- A Manifold market "Does Pangram make egregious errors?" resolved YES on 11 Nov on the strength of C1 (a 308-word 2026 paragraph); its criteria required only 250+ English words and "the latest version of Pangram". — [Manifold](https://manifold.markets/spiderduckpig/does-pangram-make-egregious-errors)
- GitHub repository search ("pangram bounty", "pangram false positive", "pangram 4.1") found no repo created for bounty hunting; the three 4.1-related repos are B2, B3 and a Spanish-language study of evading 4.1 on a 2026 novel (false negatives, not relevant). — [GitHub](https://github.com/davidhrra95/analisis-deteccion-ia-literatura)
- Hugging Face search for "pangram" returned no bounty-specific dataset beyond those already in the handoff. — [HF datasets search](https://huggingface.co/datasets?search=pangram)

### Inferences
- Combining B1–B5 and B7, well over 10 million words of pre-2022 human text have been publicly run through Pangram (mostly explicitly 4.1) with zero genuine AI or AI-assisted segments reported. This matches the handoff's 58 private zero results and Nition's "nothing… that even came up 20%".
- The only *independent* claim of a long-ish old text scoring high is A3 (70%, unpublished, no report): it would fail on publication proof and on the threshold even if true.
- Sentence- and paragraph-level false positives on old human fiction evidently existed before 4.1 (A2, A4) and the organizer says 4.1 "improved" them; for A2 the organizer's linked report shows 0% and the organizer attributes this to 4.1, but the report's model version is not visible in the static page, so this is the organizer's attribution rather than something I verified.
- Every confirmed 4.1 flag on human-typed text in section C involves 2026 writing that is short and/or written in (or toward) LLM register. None is evidence about pre-2022 prose.

### Gaps
- Round-one submissions posted as replies to the deleted bounty post, and Nition's verdicts on them, were not readable. Nition says "several people admitted they were attempting to brute force"; their corpora and counts are unknown apart from B1.
- Replies and quote-posts to the X announcement (where round-two attempts with report links would most likely appear) were not readable.
- For A4 I found only a search-engine result summary with no identifiable source post; the statement, its attribution to the organizer, the figures and any report link are all unconfirmed and should not be relied on.
- Reddit: not searched. The search tool refuses reddit.com ("not accessible to our user agent") and I did not fetch Reddit directly, so r/LocalLLaMA, r/MachineLearning and r/slatestarcodex are uncovered; no Reddit thread surfaced incidentally in general web searches. Discord: not searched; no public logs surfaced. Substack beyond the posts cited: not searched systematically.
- Prediction markets: one search restricted to Manifold, Metaculus and Polymarket found no market on whether the bounty will be claimed; the only relevant market located is the already-resolved Manifold market in section E. Metaculus and Polymarket were not browsed directly.
- For B1 the model version and per-text data are not published; for B4/B5 passage-level reports are not published (only per-book means).

---

## 4. Search methods other hunters described, and what they report works or does not

### Takeaway
Public methods are almost entirely brute-force genre sweeps and whole-corpus scans, and all report zero; no one has published a working prefilter or a predictive theory of 4.1 false positives. The only things publicly shown to trigger high scores are extreme repetition (now excluded by the gzip rule), deliberate imitation of LLM style, AI editing, machine-generated artefacts inside otherwise human text, and very short inputs.

### Cited Findings
- **Genre-breadth sweep (B1).** One hunter spent US$180 on 599 pre-2020 texts chosen to cover suspected weak spots, with a published list of roughly 100 genres, all "100% human", including: African news/opinion/sermons/poetry/student writing, advance-fee scam emails, Arabic how-to and press releases, astronomy telegrams, BBS-era text files, clinical trial descriptions, company annual reports, Congressional Record speeches, CRS reports, content-farm articles, SEC 8-K press releases, cover-letter samples, drug labels, earnings-call transcripts, Federal Register notices, Fed minutes, horoscopes, IRC logs, IRS private letter rulings, LaTeX proofs, medical dictation, NIH/NSF grant abstracts, patents, product recalls, real-estate listings, recipes (wiki and blog), safe-harbor boilerplate, software man pages, strategic plans, sustainability reports, UK Acts and policy papers, vision statements, weather forecast discussions, white papers, World Bank project documents, search-engine "poetry". [page opened via mirror] — [X, 17 Nov](https://x.com/emubrigadier/status/2122550478034915713)
- Same hunter: "the only pre-2020 texts Pangram scores as AI are the archived outputs of GPT-2", and on a rival detector one "piece of experimental poetry" scored 40% AI but nothing met the bounty bar. — [X](https://x.com/emubrigadier/status/2121416671827304748); [X](https://x.com/emubrigadier/status/2121491638346461547)
- **Whole-work scan via bulk API (B2).** Natural sections sent verbatim with line breaks preserved; per-window scores published; maximum window score 1.47 × 10⁻¹¹, i.e. not merely below threshold but numerically zero. — [GitHub](https://github.com/carterkalchik/moby-dick-pangram)
- **Never-digitized print (B7).** Scanning and OCR of out-of-print books produced flags only where the OCR model hallucinated content; the author notes Pangram's team recommends human review. — [Substack](https://veryfineprint.substack.com/p/scanning-for-pangram-errors)
- **Regional-English hypothesis tested and not supported.** A linguist's argument that formal Nigerian-style English should be a rich source of false positives was summarized and tested by others: "Pangram and GPTZero both said that 0.00% of the 7.4m words written before AI were produced by AI"; "it was an interesting hypothesis that, upon investigation, was falsified." [page opened] — [Capital Gains, 18 Nov](https://capitalgains.thediff.co/p/pangram-works); data at [demo page](https://tuhinjubcse.github.io/pangram-gptzero-books_zimb.html)
- **Extreme repetition (the only success).** Found by one user and offered half-jokingly; now excluded. — [X](https://x.com/cauliflwr_human/status/2121831946972172694)
- **Sponsor's assessment of brute force:** "Several people admitted they were attempting to brute force find a result. No-one could find anything of sufficient length that even came up 20% AI". — [Bluesky](https://bsky.app/profile/nition.bsky.social/post/3n3737quhzs2s)
- **Why vendor benchmark rates look higher than hunters' experience:** "their threshold for false positive is >0% marked as AI (rather than 75%), and their minimum word count is shorter." — [Bluesky](https://bsky.app/profile/nition.bsky.social/post/3n3ac7n3cx22w)
- **Untested hypotheses floated since the round-two launch (Bluesky):**
  - "if you took a sample of 200+ Kenyan and Nigerian *unpublished* college essays from 2015-20, you'd get at least one false +. This closes that off." (excluded by the publication requirement) — [Bluesky](https://bsky.app/profile/faerychurch.bsky.social/post/3n3lojfn7kk2a)
  - "Someone who lives in an African country might be able to find obscure books in a recent enough date range that wouldn't automatically flag human for archaicism". — [Bluesky](https://bsky.app/profile/faerychurch.bsky.social/post/3n3o672f5ic23)
  - "My concern is that pangram is partially a 'text age' classifier, which would artificially lower false positives on pre-2021 text." — [Bluesky](https://bsky.app/profile/titotal.bsky.social/post/3n3lrh3ulzs27)
  - Published web text may sit in the detector backbone's pretraining data, so published-only rules select for text the model has effectively seen. — [Bluesky](https://bsky.app/profile/faerychurch.bsky.social/post/3n3o65lw4jk23)
  - An ML researcher: "I would love a better mental model of what generates pangram false positives. Great opportunity here for someone to work out a theory!" — [Bluesky](https://bsky.app/profile/eugenevinitsky.bsky.social/post/3n3miqphols2t)
- **Instability on short inputs:** a one-phrase edit flipped a ~60-word note from human to AI, and a second user got AI for both versions. — [LessWrong shortform](https://www.lesswrong.com/posts/CRYqGwXY2repYbpco/matthew-yotko-s-shortform)

### Inferences
- Genre diversity alone has been tried at scale and does not work; B1 already covered most "obvious" formulaic genres (press releases, horoscopes, listings, boilerplate, templates, content farms) on pre-2020 text with zero hits. A new search would need a different axis (e.g. 2020–2021 text, which round one excluded and B1 did not cover; languages other than English/Arabic; or text whose register resembles current LLM output for reasons specific to its author).
- No public hunter describes a local-detector prefilter that successfully predicted a Pangram hit (the handoff's lhallee lead already showed one such prefilter returning ten of ten human).
- The numerically-zero window scores in B2 suggest that for canonical literature there is no "near miss" gradient to climb; partial flags, where they exist, would have to be found rather than approached incrementally.

### Gaps
- No hunter has published per-text Pangram outputs for a failed sweep other than B2 and B3, so it is not possible to see which genres came closest.
- I found no public account of anyone systematically testing 2020–2021 web text, non-English text beyond Arabic/Korean, or translations for the bounty.

---

## 5. What Pangram staff have said about which human text is most at risk, and any hints

### Takeaway
Pangram's own published guidance points to short, formulaic, list-like or template text and to recipes and poetry as its weakest domains, and its CEO says deliberate LLM-style imitation can trigger a flag; staff have given no hint about where a qualifying long, old, natural text might be found.

### Cited Findings
- Vendor guidance shown on the public report page I opened: "we recommend against screening things like short bullet point lists and outlines, math, very short (e.g. single sentences) responses, and extremely formulaic text such as long lists of data, spreadsheets, template based writing, and instruction manuals." Also: "you can be more confident in Pangram's accuracy when the text is long, in complete sentences, and requires more original input from the writer." [page opened] — [public report page FAQ](https://www.pangram.com/history/818cdbc9-03c4-425d-809e-b79868cca58c)
- CTO's blog (15 Sep 2025, pre-4.x): "domains such as recipes and poetry are the weakest," because "the text tends to be short, not written in complete sentences"; listed false-positive rates include Recipes 0.23%, Wikipedia (Arabic) 0.08%, Wikipedia (Spanish) 0.07%, How-To Articles 0.07%, Poems 0.05%, Wikipedia (English) 0.016%, Creative Writing/Short Stories 0.009%, Academic Essays 0.004%, Books 0.003%, News Articles 0.001%. [page opened] — [Pangram blog](https://pangram.com/blog/all-about-false-positives-in-ai-detectors)
- Same blog: internal unit tests "require us to predict human for documents like the Declaration of Independence". — [Pangram blog](https://pangram.com/blog/all-about-false-positives-in-ai-detectors)
- Bounty rules: "A sample of tested poems, recipes, and a series of prose samples that would be considered in-scope all landed between a gzip compression ratio of 0.4 and 0.6. The lowest was a government document at 0.37." — [X](https://x.com/max_spero_/status/2127543035588403695)
- CEO on a 2018 fiction false positive: "this should be improved in our latest 4.1 model. Apologies about the false positive!" — [Bluesky](https://bsky.app/profile/max.pangram.com/post/3mydkaoh6hk2e)
- CEO on segment behaviour in 3.3 (Substack note, 20 Jul 2026, summarized by the fetch tool rather than quoted in full): the model analysed segments of roughly 150–350 words; a short mostly-human passage containing some AI text could be labelled wholly AI; the next version would include architectural changes to address this. [page opened; paraphrase] — [Substack note](https://substack.com/@maxspero/note/c-297953357)
- CEO on deliberate triggers: "doable, I've done this too. the metaphor I like here is that you can bring a gun-shaped object to TSA to intentionally trigger a false positive". — [Bluesky](https://bsky.app/profile/max.pangram.com/post/3n3lofklcuc2a)
- CEO on mechanism: "Pangram doesn't do any search, it's just an authorship classification model using machine learning! I agree it's not perfect, but it was the best I could think of for a way to guarantee provably-human text". — [Bluesky](https://bsky.app/profile/max.pangram.com/post/3n3laohzt3s2w)
- CEO on the limits of the pre-2022 test: replying to "pre-2021 writing [is] an incomplete yardstick for current human writing", "Agreed on this one, and we are looking for ways to better evaluate 2026 writing!" — [Bluesky](https://bsky.app/profile/max.pangram.com/post/3n3logchwn22a)
- CEO on the never-digitized books test: "we've also been evaluated with old books that never existed on the internet but were scanned in for the purpose of testing pangram". — [Bluesky](https://bsky.app/profile/max.pangram.com/post/3n3locdax5k2a)
- CEO's call for third-party benchmarks (27 Oct 2026) lists areas Pangram wants evaluated: latest frontier models, mixed authorship "from light grammatical edits to full co-authorship", "sliced evals around language, background, or ethnicity". A fuller version circulated as an image adds "newly scanned historical documents", "technical writing, math equations, or code", speech-to-text output and other languages. [page opened; image viewed] — [Bluesky thread](https://bsky.app/profile/max.pangram.com/post/3myuz3taww226); [image attached to X post](https://x.com/keysmashbandit/status/2122403673288650969)
- Pangram's stated purpose for the bounty: "A world where accurate AI detection exists enables readers to direct their attention according to their values…" — [X](https://x.com/max_spero_/status/2127543033184809289)

### Inferences
- Staff guidance and the 2025 domain table both point at recipes, how-to articles, poems and non-English encyclopedic text as relatively weakest; the rules explicitly treat poems, recipes and government documents as in-scope. However B1 tested 51 recipes, 32 poems, 35 Arabic texts and 31 formulaic items with zero hits, so the 2025 table should not be read as a 4.1 map.
- The model's public documentation frames residual false positives as short-segment phenomena; the 750-word, 75% bar is designed to sit far above that.
- The areas Pangram asks outsiders to evaluate (scanned historical documents, technical/math/code text, other languages, different author backgrounds) are plausibly the areas it has least evidence on, but that is an inference, not a statement of weakness.

### Gaps
- I found no statement by the CTO or other staff about the bounty at all; all bounty commentary located is from the CEO.
- No staff hint about likely winning categories was found in the readable material; any such hint in X replies would not have been visible to me.
- The 4.1 model card's per-domain breakdown (if any) was not re-opened here because the handoff already covers the model card.

---

## 6. Categories Pangram treats as ineligible in practice

### Takeaway
The written exclusions are machine-generated text, "Google translated"/machine-translated text, text "produced by an algorithm", modified text, unpublished text, and "unnaturally formulaic or repetitive" text (gzip ratio under 0.25), with Pangram's eligibility decision final; I found no public Pangram statement specifically about SEO/content-mill, spun or template text from the GPT-3 era, though the CEO has elsewhere declined to treat undated-provenance "human" text as guaranteed AI-free.

### Cited Findings
- Requirement 4: "The text is human-written, and not machine-generated, Google translated, or produced by an algorithm." Form wording: "not machine-generated, machine translated, or produced by an algorithm". — [X](https://x.com/max_spero_/status/2127543035588403695); [Form](https://docs.google.com/forms/d/e/1FAIpQLSet3W5yqS8g93SpZ7qyvaaw2uOq3ihtFNl3TWu19DUCcNIsrA/viewform)
- Requirement 5 and the form's self-declaration "Is the text is repetitive or formulaic?"; the numeric test is gzip ≥ 0.25 but the lead sentence ("not unnaturally formulaic or repetitive") is broader than the number, and "Pangram's decision on whether a submission is eligible is final." — [Form](https://docs.google.com/forms/d/e/1FAIpQLSet3W5yqS8g93SpZ7qyvaaw2uOq3ihtFNl3TWu19DUCcNIsrA/viewform)
- Asked "How do you define 'unnaturally formulaic or repetitive'", the only answer in the thread was another user quoting the gzip sentence; the organizer did not elaborate. — [Bluesky](https://bsky.app/profile/rocksolidsites.com/post/3n3lj7kylf22b)
- Round-one precedent for trick answers: "output from GPT-2, machine translation, markov chains, the same word 500 times etc." — [pastebin](https://pastebin.com/NDBf0GPT)
- Requirement 3 requires the text "as submitted" to be "unmodified" and "first published" by the cutoff with "credible proof"; a critic notes "Only if it is already published, which restricts the pool significantly." — [Form](https://docs.google.com/forms/d/e/1FAIpQLSet3W5yqS8g93SpZ7qyvaaw2uOq3ihtFNl3TWu19DUCcNIsrA/viewform); [Bluesky](https://bsky.app/profile/faerychurch.bsky.social/post/3n3mzlk6ok22a)
- CEO on why older vendor-reported error rates should be discounted: "this was an old Pangram 2 model, and the human examples in this were 2024 news articles, so not necessarily guaranteed to be AI-free." — [Bluesky](https://bsky.app/profile/max.pangram.com/post/3myeiw57b4c22)
- Pangram treated OCR-hallucinated passages inside scanned human books as correctly flagged machine text, not false positives (per the third-party tester and a hunter's summary). — [Substack](https://veryfineprint.substack.com/p/scanning-for-pangram-errors); [X](https://x.com/emubrigadier/status/2121708642609283449)
- A hunter's tested set included 18 "software-written: bot news, SCIgen, SEO, templates" items and 18 "content-farm articles, cover-letter samples" from before 2020. The same post says none of the 599 scored above 0% AI while its postscript says archived GPT-2 outputs do score as AI and were "not part of the experiment". — [X](https://x.com/emubrigadier/status/2121416671827304748)

### Inferences
- A passage that owes its score to template structure, list formatting or boilerplate could clear the gzip number and still be rejected under the "unnaturally formulaic" wording, since the number is offered "for the avoidance of doubt" as a floor and the decision is discretionary and final.
- For 2020–2021 web text, the burden is on the submitter to show human authorship; given the CEO's stated scepticism about undated "human" corpora and the explicit "produced by an algorithm" clause, content-mill, spun, auto-generated or bulk-translated pages are the category most likely to be ruled ineligible even with a valid Wayback date. This is my reading; Pangram has not said so in terms.
- OCR'd scans are acceptable as proof ("a scan of a never-digitized book") but OCR errors in the submitted text would both breach "unmodified" and risk being judged machine-generated.
- Human translations are not excluded by the wording (only "Google translated"/"machine translated"); the dated edition of the translation would have to be the pre-2022 publication.

### Gaps
- No public ruling on any specific round-two submission exists yet, so "ineligible in practice" cannot be documented from decisions; everything above is rule text plus adjacent statements.
- No Pangram statement was found on: SEO/content-mill text, article spinners, GPT-3-era (2020–2021) machine text on the web, templates, legal/government boilerplate, transcripts, or whether front matter/bibliographies may be trimmed.
- Whether a text in a non-English or unsegmented language is acceptable, and how its words are counted, was asked publicly and not answered where I could see.
