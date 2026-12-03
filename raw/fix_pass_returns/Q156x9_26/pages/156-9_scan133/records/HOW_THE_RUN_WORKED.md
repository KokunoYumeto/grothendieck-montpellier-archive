# How the run worked: Q156x9_26_156-9_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_26_156-9_133

Page: cote 156-9, scan 133. Written by tools/done.py from out/progress.log, 2026-12-03 14:46:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:24:59 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=17
2026-12-03 14:27:01 UTC  CROP  P01 P01_c01.jpg scan_box=859,127,933,201 size=700x700
2026-12-03 14:27:01 UTC  CROP  P02 P02_c01.jpg scan_box=1021,115,1113,198 size=700x632
2026-12-03 14:27:02 UTC  CROP  P03 P03_c01.jpg scan_box=1200,123,1288,196 size=700x581
2026-12-03 14:27:02 UTC  CROP  P04 P04_c01.jpg scan_box=809,209,1080,435 size=700x584
2026-12-03 14:27:02 UTC  CROP  P05 P05_c01.jpg scan_box=307,454,539,557 size=700x311
2026-12-03 14:27:02 UTC  CROP  P06 P06_c01.jpg scan_box=693,471,753,560 size=472x700
2026-12-03 14:27:02 UTC  CROP  P07 P07_c01.jpg scan_box=717,412,810,501 size=700x670
2026-12-03 14:27:02 UTC  CROP  P08 P08_c01.jpg scan_box=463,584,781,741 size=700x346
2026-12-03 14:27:03 UTC  CROP  P09 P09_c01.jpg scan_box=837,601,905,672 size=670x700
2026-12-03 14:27:03 UTC  CROP  P10 P10_c01.jpg scan_box=989,592,1059,662 size=700x700
2026-12-03 14:27:03 UTC  CROP  P11 P11_c01.jpg scan_box=304,723,719,840 size=700x197 on=G02
2026-12-03 14:27:03 UTC  CROP  P14 P14_c01.jpg scan_box=461,1670,716,1781 size=700x305
2026-12-03 14:27:03 UTC  CROP  P15 P15_c01.jpg scan_box=569,1770,811,1876 size=700x307
2026-12-03 14:27:03 UTC  CROP  P16 P16_c01.jpg scan_box=261,1952,372,2018 size=700x416
2026-12-03 14:27:04 UTC  CROP  P17 P17_c01.jpg scan_box=410,1926,515,2020 size=700x627
2026-12-03 14:27:04 UTC  CROP  P18 P18_c01.jpg scan_box=7,382,659,1029 size=700x695 on=page.jpg
2026-12-03 14:27:04 UTC  CROP  P18 P18_c02.jpg scan_box=311,594,894,1216 size=656x700 on=page.jpg
2026-12-03 14:27:04 UTC  CROP  P18 P18_c03.jpg scan_box=7,857,639,1492 size=697x700 on=page.jpg
2026-12-03 14:27:04 UTC  CROP  P18 P18_c04.jpg scan_box=3,1348,571,1954 size=656x700 on=page.jpg
2026-12-03 14:29:27 UTC  READINGS  places=16 letters=28 seen_sha256=650182bef82a684055d8de4ea1b15fdf445990eede583a96ae627f6172616681
2026-12-03 14:31:31 UTC  APPLY  places=16 changed=12 page_sha256=f6936718bbfd6339019fe006b6047fdd56b7b6706d7197e78b7d402f3c2e3d8b answers_sha256=2e4bec0b126d78ab49762382763f2f9f830ebf73b7b56637ff53253bd7053392 unknown_commands=0
2026-12-03 14:31:31 UTC  DONE  all conditions hold
2026-12-03 14:46:12 UTC  DONE  all conditions hold
```
