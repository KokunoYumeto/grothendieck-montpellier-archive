# How the run worked: Q157x5_47_157-5_239

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_47_157-5_239

Page: cote 157-5, scan 239. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:27 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=18
2026-12-03 15:52:15 UTC  CROP  P01 P01_c01.jpg scan_box=1057,100,1226,170 size=700x290
2026-12-03 15:52:15 UTC  CROP  P03 P03_c01.jpg scan_box=1341,477,1508,568 size=700x381
2026-12-03 15:52:15 UTC  CROP  P06 P06_c01.jpg scan_box=1268,778,1366,861 size=700x593
2026-12-03 15:52:15 UTC  CROP  P07 P07_c01.jpg scan_box=515,906,630,1025 size=676x700
2026-12-03 15:52:16 UTC  CROP  P08 P08_c01.jpg scan_box=956,1006,1216,1106 size=700x269
2026-12-03 15:52:16 UTC  CROP  P13 P13_c01.jpg scan_box=1447,1555,1586,1668 size=700x569
2026-12-03 15:52:16 UTC  CROP  P14 P14_c01.jpg scan_box=926,1820,1098,1941 size=700x492
2026-12-03 15:52:16 UTC  CROP  P16 P16_c01.jpg scan_box=439,1980,575,2108 size=700x659
2026-12-03 15:52:17 UTC  CROP  P18 P18_c01.jpg scan_box=965,2001,1200,2145 size=700x429
2026-12-03 15:53:29 UTC  READINGS  places=9 letters=9 seen_sha256=3d4ce5f669a37ee5ca24edee44f1389e6a9a05f6d68a81e995dec68c48d38553
2026-12-03 15:54:35 UTC  CROP  P04 P04_c01.jpg scan_box=409,644,592,739 size=700x363 on=G02
2026-12-03 15:54:35 UTC  CROP  P15 P15_c01.jpg scan_box=1397,1778,1528,1896 size=700x631 on=G04
2026-12-03 15:54:36 UTC  CROP  P11 P11_c01.jpg scan_box=456,1537,653,1641 size=700x370 on=G03
2026-12-03 15:57:44 UTC  CROP  P09 P09_c01.jpg scan_box=904,1213,977,1303 size=568x700 on=G03
2026-12-03 15:57:44 UTC  CROP  X01 X01_c01.jpg scan_box=655,1038,778,1122 size=700x478 on=G03
2026-12-03 15:58:39 UTC  APPLY  places=9 changed=8 page_sha256=911cfbc8fb0af7466818b4eb122e0719fa0ea066f6d3aa177cf8b24a954c2383 answers_sha256=48173e4f428c0ae7520e564e3389646cda51575cbdd49746e67e84f03f19f369 unknown_commands=0
2026-12-03 15:58:39 UTC  DONE  all conditions hold
```
