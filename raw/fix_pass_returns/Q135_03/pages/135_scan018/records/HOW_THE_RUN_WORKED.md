# How the run worked: Q135_03_135_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_03_135_018

Page: cote 135, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:58 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=16
2026-12-02 11:49:50 UTC  CROP  P05 P05_c01.jpg scan_box=1099,413,1290,501 size=700x323
2026-12-02 11:49:50 UTC  CROP  P08 P08_c01.jpg scan_box=527,790,1067,878 size=700x114
2026-12-02 11:49:50 UTC  CROP  P12 P12_c01.jpg scan_box=1107,1433,1391,1544 size=700x274
2026-12-02 11:49:51 UTC  CROP  P14 P14_c01.jpg scan_box=872,1747,968,1834 size=700x634
2026-12-02 11:49:51 UTC  CROP  P15 P15_c01.jpg scan_box=955,1745,1157,1829 size=700x291
2026-12-02 11:49:51 UTC  CROP  P16 P16_c01.jpg scan_box=503,1834,1091,1934 size=700x119
2026-12-02 11:49:51 UTC  CROP  P16 P16_c02.jpg scan_box=1174,1840,1665,2062 size=700x316
2026-12-02 11:49:51 UTC  CROP  P10 P10_c01.jpg scan_box=268,1060,448,1134 size=700x288
2026-12-02 11:49:52 UTC  CROP  P06 P06_c01.jpg scan_box=315,593,528,675 size=700x269
2026-12-02 11:49:52 UTC  CROP  P09 P09_c01.jpg scan_box=620,944,741,1029 size=700x492
2026-12-02 11:51:21 UTC  READINGS  places=7 letters=13 seen_sha256=bb3e1e32c23b0a3d91533c8177abfaab2ca355f70ca64ae0dc6aa0d513e9f23f
2026-12-02 11:54:16 UTC  CROP  X01 X01_c01.jpg scan_box=808,247,1030,324 size=700x243 on=G01
2026-12-02 11:54:16 UTC  CROP  X02 X02_c01.jpg scan_box=1096,410,1186,497 size=700x677 on=G02
2026-12-02 11:55:03 UTC  APPLY  places=7 changed=5 page_sha256=3e052e70b6aa673eac0be5f072db7fd9b818f88dc5d0212560ecebec8cd16003 answers_sha256=34d53ad89196b687ba87e66b0cd267e1206b103076378156a472c14ea9da218d unknown_commands=0
2026-12-02 11:55:04 UTC  DONE  all conditions hold
2026-12-02 12:19:43 UTC  DONE  all conditions hold
```
