# Would an AI detector flag Gertrude Stein?

> She was one having, she was one who had had family living.
>
> — Gertrude Stein, [*Portrait of Constance Fletcher*](repetition/7_stein_constance_fletcher_complete.txt), 1922

I ran the whole portrait through Pangram 4.1, an AI writing detector. It counted 3,110 words and called [every one of them human](repetition/results.md).

Why Stein? I was chasing a bounty. I wanted to see if the way she repeats herself, with tiny changes each time, would trip up the detector.

To win, I needed a passage of at least 750 consecutive words. Pangram had to mark three quarters or more of it as AI-generated or AI-assisted. I also had to prove that someone had published those exact words before 2022. [The rules](research/handoff.md#what-counts-as-a-win) excluded tricks like copying the same sentence hundreds of times.

**I never found a passage that qualified.** The closest I came was an essay that got three very different answers depending on which paragraphs I picked.

## One essay, three verdicts

I tried three passages from *A Resolute Thomas Bernhard*, an essay about the Austrian novelist. They were all about the same length.

- **767 words.** Pangram marked 3.8% of the passage as AI-assisted.
- **770 words.** It called the whole passage human.
- **825 words.** It marked **84.3%** of the passage as AI-generated.

That last one was long enough and scored high enough. The catch was the date. The essay came out in spring 2026.

So I went looking for older writing about Bernhard. I found [a single paragraph](gradient/bernhard/buchholz/buchholz_passage.txt) in a 2010 dissertation that ran to 850 words by Pangram’s count. It came back 100% human.

The part that stuck with me was how easy it would have been to tell two different stories about the 2026 essay just by picking different paragraphs. Those scores alone can't tell us how the author wrote it.

## What else did I try?

**Poetry.** I sorted long poems by how much they repeated themselves and started with the most repetitive. For each one, I took the opening lines up to the first line break at or after 760 words. Pangram called [all 234 excerpts](gradient/RESULTS.md#poetry-sweep) human.

**Working backwards.** What if I started with [texts Pangram had already flagged](research/notes/per_document_score_datasets.md) and tracked down when they were published? I found 27 that were long enough and scored high enough. Seventeen were too recent. For the other ten, I couldn't find a dated copy that proved the wording was old enough.

I picked unusual writing on purpose. This search can't tell us how often Pangram gets ordinary writing wrong.

[Read the experiment log](gradient/RESULTS.md) · [See the chart](chart/pangram_scans_light_v2.png) · [Explore the sources](research/README.md)

<details>
<summary>How to check the numbers</summary>

Run these from the repository root with Python 3. Both commands work offline and use only the standard library.

```sh
python3 tools/verify.py
python3 gradient/pub_hist.py
```

The [first command](tools/verify.py) checks the saved files and counts. The [second](gradient/pub_hist.py) shows how Pangram scored shorter sections of the archived texts. Neither submits anything to Pangram.

The [queue](gradient/poetry/queue.json) lists 236 poems. The experiment log records 234 completed scans. I used the logged count because the archive doesn't show what happened to the other two. The [chart](chart/README.md) shows scores for short sections of text. It leaves out the later scans of the 2026 essay.

</details>

*Private research notes, December 2026. The archive includes third-party texts and private report references.*
