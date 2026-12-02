# How the run worked: Q51_04_51_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_04_51_022

Page: cote 51, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:40 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=15
2026-12-02 11:52:23 UTC  CROP  P01 P01_c01.jpg scan_box=1614,7,1721,142 size=555x700 on=page.jpg
2026-12-02 11:52:23 UTC  CROP  P03 P03_c01.jpg scan_box=1332,183,1433,241 size=700x402
2026-12-02 11:52:24 UTC  CROP  P04 P04_c01.jpg scan_box=728,432,1297,497 size=700x80
2026-12-02 11:52:24 UTC  CROP  P06 P06_c01.jpg scan_box=1105,698,1498,910 size=700x378
2026-12-02 11:52:24 UTC  CROP  P06 P06_c02.jpg scan_box=428,1187,784,1343 size=700x307
2026-12-02 11:52:24 UTC  CROP  P08 P08_c01.jpg scan_box=434,1466,643,1603 size=700x459
2026-12-02 11:52:24 UTC  CROP  P09 P09_c01.jpg scan_box=1095,1484,1295,1557 size=700x256
2026-12-02 11:52:25 UTC  CROP  P11 P11_c01.jpg scan_box=1539,1489,1638,1558 size=700x488
2026-12-02 11:52:25 UTC  CROP  P12 P12_c01.jpg scan_box=549,1685,674,1766 size=700x454
2026-12-02 11:52:25 UTC  CROP  P13 P13_c01.jpg scan_box=1344,1757,1657,1822 size=700x145
2026-12-02 11:52:25 UTC  CROP  P15 P15_c01.jpg scan_box=1578,1981,1712,2064 size=700x434
2026-12-02 11:52:26 UTC  CROP  P17 P17_c01.jpg scan_box=66,1942,189,2104 size=531x700 on=page.jpg
2026-12-02 11:54:16 UTC  READINGS  places=11 letters=20 seen_sha256=ca2eab0f5e84aef0df48a6093b6f80ea23ecc76df98c3d1db1af437f4d82ae2e
2026-12-02 11:57:04 UTC  CROP  P06 P06_c03.jpg scan_box=822,1010,910,1119 size=565x700
2026-12-02 11:58:56 UTC  APPLY  places=11 changed=6 page_sha256=b8f88c9199c41150e306dac437fe414b1ddc9b20ab8db077a5ce23b31d9e3786 answers_sha256=db7c0937527fbe857275fdeded6922653ef64b4ca5b0118fa22b6a63a34edfba unknown_commands=0
2026-12-02 11:58:56 UTC  DONE  all conditions hold
2026-12-02 12:02:22 UTC  DONE  all conditions hold
```
