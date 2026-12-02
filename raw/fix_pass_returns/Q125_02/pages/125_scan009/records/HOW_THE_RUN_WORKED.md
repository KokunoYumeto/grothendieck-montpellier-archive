# How the run worked: Q125_02_125_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q125_02_125_009

Page: cote 125, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:13:55 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=8
2026-12-02 13:15:33 UTC  CROP  P01 P01_c01.jpg scan_box=1266,140,1345,200 size=700x532
2026-12-02 13:15:33 UTC  CROP  P02 P02_c01.jpg scan_box=1373,140,1457,209 size=700x575
2026-12-02 13:15:33 UTC  CROP  P03 P03_c01.jpg scan_box=1587,139,1651,201 size=700x678
2026-12-02 13:15:33 UTC  CROP  P04 P04_c01.jpg scan_box=568,229,754,287 size=700x218
2026-12-02 13:15:33 UTC  CROP  P05 P05_c01.jpg scan_box=1515,557,1592,624 size=700x609
2026-12-02 13:15:33 UTC  CROP  P06 P06_c01.jpg scan_box=1590,538,1698,609 size=700x460
2026-12-02 13:15:34 UTC  CROP  P07 P07_c01.jpg scan_box=442,739,894,823 size=700x130
2026-12-02 13:15:34 UTC  CROP  P08 P08_c01.jpg scan_box=769,840,1046,921 size=700x205
2026-12-02 13:17:35 UTC  READINGS  places=8 letters=14 seen_sha256=0fd966219ffc6f5ea3b3d9f47dff5ff1bc022c6f853ae4fd8c153ab889d91626
2026-12-02 13:19:13 UTC  CROP  X01 X01_c01.jpg scan_box=582,390,858,500 size=700x279 on=page.jpg
2026-12-02 13:21:08 UTC  APPLY  places=8 changed=4 page_sha256=feb2305fa1eafa706092b03ffd4dfc9fc4f15ca1e4501a808ecbf4dd6e4be818 answers_sha256=fbdedae66bff6681b0b4bdbd6e0054cb3e971948969377f31150caf8fe391205 unknown_commands=0
2026-12-02 13:21:08 UTC  DONE  all conditions hold
2026-12-02 13:23:22 UTC  DONE  all conditions hold
```
