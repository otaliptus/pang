# Scan chart

[Study overview](../README.md) · [Source values](scores_encoded.txt) · [Featured SVG](pangram_scans_light_v2.svg) · [Featured PNG](pangram_scans_light_v2.png)

The 726 characters in `scores_encoded.txt` represent 363 scan positions. Read two characters at a time. The letters `a` through `j` stand for digits 0 through 9. Each pair encodes the magnitude of a negative base-10 exponent, so `aj` represents 10⁻⁹. The pair `zz` marks a recorded zero.

The featured plot stretches the upper end of the scale using the square root of the exponent magnitude. It places zeros in a separate band and offsets them vertically for legibility. The red line at about 0.5 illustrates a window-level threshold. The study evaluated eligibility using combined coverage across the whole document.

The plotting script assigns positions 1–78 to mixed texts, 79–127 to targeted probes and 128–363 to long poems. The last group occupies 236 positions. The [research log](../gradient/RESULTS.md#poetry-sweep) records 234 completed poetry scans. There is no complete position-to-report mapping, so use the research log for the scan count.

## Figure variants

All six scripts read the same input. Run a script from this directory to overwrite its matching SVG and HTML. Each PNG was exported separately.

| Script | Preview |
| --- | --- |
| [make_chart_light2.py](make_chart_light2.py) | [Light, featured in the README](pangram_scans_light_v2.png) |
| [make_chart.py](make_chart.py) | [Original](pangram_scans.png) |
| [make_chart_v2.py](make_chart_v2.py) | [Dramatic](pangram_scans_dramatic.png) |
| [make_chart_v3.py](make_chart_v3.py) | [Dramatic v2](pangram_scans_dramatic_v2.png) |
| [make_chart_v4.py](make_chart_v4.py) | [Dramatic v3](pangram_scans_dramatic_v3.png) |
| [make_chart_v4_light.py](make_chart_v4_light.py) | [Dramatic v3, light](pangram_scans_dramatic_v3_light.png) |
