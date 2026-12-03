# How the run worked: Q157x1_32_157-1_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_32_157-1_161

Page: cote 157-1, scan 161. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:59 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=27
2026-12-03 15:31:01 UTC  CROP  P02 P02_c01.jpg scan_box=851,229,1001,314 size=700x397
2026-12-03 15:31:01 UTC  CROP  P06 P06_c01.jpg scan_box=379,529,503,623 size=700x531
2026-12-03 15:31:01 UTC  CROP  P08 P08_c01.jpg scan_box=795,674,947,759 size=700x391
2026-12-03 15:31:02 UTC  CROP  P09 P09_c01.jpg scan_box=402,863,677,961 size=700x249
2026-12-03 15:31:02 UTC  CROP  P15 P15_c01.jpg scan_box=1472,1038,1675,1142 size=700x359
2026-12-03 15:31:02 UTC  CROP  P16 P16_c01.jpg scan_box=1228,1163,1580,1254 size=700x181
2026-12-03 15:31:02 UTC  CROP  P20 P20_c01.jpg scan_box=1133,1371,1317,1445 size=700x282
2026-12-03 15:31:03 UTC  CROP  P21 P21_c01.jpg scan_box=481,1514,650,1628 size=700x472
2026-12-03 15:31:03 UTC  CROP  P24 P24_c01.jpg scan_box=1325,1636,1623,1745 size=700x256
2026-12-03 15:31:03 UTC  CROP  P28 P28_c01.jpg scan_box=20,1478,332,1775 size=700x666
2026-12-03 15:31:04 UTC  CROP  P29 P29_c01.jpg scan_box=24,1621,424,1983 size=700x634
2026-12-03 15:31:04 UTC  CROP  P30 P30_c01.jpg scan_box=280,1926,662,2331 size=660x700
2026-12-03 15:33:25 UTC  READINGS  places=12 letters=12 seen_sha256=a8aa89a43c7831244b3ab4c56260e99e25fd8ff225ff1241eaf38430b20d2561
2026-12-03 15:35:06 UTC  CROP  P29 P29_c02.jpg scan_box=382,1675,530,1784 size=700x516
2026-12-03 15:35:07 UTC  CROP  P30 P30_c02.jpg scan_box=559,1640,1033,1998 size=700x529 on=G04
2026-12-03 15:35:07 UTC  CROP  X01 X01_c01.jpg scan_box=1302,798,1468,903 size=700x443 on=G02
2026-12-03 15:36:56 UTC  APPLY  places=12 changed=10 page_sha256=d9f1ca32dd46794dbe5d0891117001a55e91439289a1c4961d528c96e969a4bd answers_sha256=2432ea902990f4a38532d6a9b6f56ca564f481e2a97fceb368098de96ec58e62 unknown_commands=0
2026-12-03 15:36:56 UTC  DONE  all conditions hold
2026-12-03 15:57:42 UTC  DONE  all conditions hold
```
