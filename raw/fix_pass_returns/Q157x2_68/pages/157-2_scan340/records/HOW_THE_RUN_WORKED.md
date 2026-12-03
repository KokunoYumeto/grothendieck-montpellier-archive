# How the run worked: Q157x2_68_157-2_340

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_68_157-2_340

Page: cote 157-2, scan 340. Written by tools/done.py from out/progress.log, 2026-12-03 18:25:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: X02 (none (G05 x1.00)).

## The log

```
2026-12-03 18:21:01 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=13
2026-12-03 18:21:44 UTC  CROP  P01 P01_c01.jpg scan_box=627,160,807,238 size=700x303
2026-12-03 18:21:44 UTC  CROP  P01 P01_c02.jpg scan_box=1447,158,1634,234 size=700x284
2026-12-03 18:21:44 UTC  CROP  P02 P02_c01.jpg scan_box=1110,369,1218,435 size=700x428
2026-12-03 18:21:44 UTC  CROP  P03 P03_c01.jpg scan_box=1105,445,1541,567 size=700x196
2026-12-03 18:21:45 UTC  CROP  P03 P03_c02.jpg scan_box=619,612,902,770 size=700x391
2026-12-03 18:21:45 UTC  CROP  P03 P03_c03.jpg scan_box=1304,747,1511,837 size=700x304
2026-12-03 18:21:45 UTC  CROP  P04 P04_c01.jpg scan_box=1227,884,1428,962 size=700x272
2026-12-03 18:21:45 UTC  CROP  P05 P05_c01.jpg scan_box=818,1074,1245,1178 size=700x170
2026-12-03 18:21:45 UTC  CROP  P06 P06_c01.jpg scan_box=1513,1097,1624,1162 size=700x410
2026-12-03 18:21:45 UTC  CROP  P09 P09_c01.jpg scan_box=730,1660,832,1732 size=700x494
2026-12-03 18:21:46 UTC  CROP  P11 P11_c01.jpg scan_box=638,1935,826,2016 size=700x302
2026-12-03 18:21:46 UTC  CROP  P13 P13_c01.jpg scan_box=583,2169,1216,2337 size=700x186
2026-12-03 18:22:34 UTC  READINGS  places=9 letters=9 seen_sha256=55295df99d4fa24bfcc89cb8f6f5232b11b95410c1c6bfe4b4cd6e89f85ab4ec
2026-12-03 18:23:17 UTC  CROP  P03 P03_c04.jpg scan_box=1021,490,1109,554 size=700x509
2026-12-03 18:23:17 UTC  CROP  X01 X01_c01.jpg scan_box=981,1405,1094,1476 size=700x440 on=G04
2026-12-03 18:25:53 UTC  APPLY  places=9 changed=7 page_sha256=aebea993434343378b0a45d695c28a73da70a9ddf9aa0fa2e95761b6d337d85f answers_sha256=684b0bd70d4452ffa80fb05cfe2b9b0fb5bc8b53e9427779911990827df0c5c2 unknown_commands=0
2026-12-03 18:25:53 UTC  DONE  all conditions hold
```
