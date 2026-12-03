# How the run worked: Q156x7_14_156-7_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_14_156-7_076

Page: cote 156-7, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 14:59:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:55:33 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=15
2026-12-03 14:56:23 UTC  CROP  P02 P02_c01.jpg scan_box=646,360,841,440 size=700x287
2026-12-03 14:56:23 UTC  CROP  P03 P03_c01.jpg scan_box=988,606,1274,697 size=700x223
2026-12-03 14:56:23 UTC  CROP  P04 P04_c01.jpg scan_box=368,752,1039,852 size=700x104
2026-12-03 14:56:23 UTC  CROP  P06 P06_c01.jpg scan_box=704,924,812,1041 size=646x700
2026-12-03 14:56:23 UTC  CROP  P06 P06_c02.jpg scan_box=1014,911,1118,1015 size=700x700
2026-12-03 14:56:24 UTC  CROP  P06 P06_c03.jpg scan_box=513,1063,634,1186 size=689x700
2026-12-03 14:56:24 UTC  CROP  P07 P07_c01.jpg scan_box=1518,1221,1627,1278 size=700x366 on=G03
2026-12-03 14:56:24 UTC  CROP  P08 P08_c01.jpg scan_box=1053,1360,1181,1451 size=700x498
2026-12-03 14:56:24 UTC  CROP  P09 P09_c01.jpg scan_box=532,1464,861,1558 size=700x200
2026-12-03 14:56:24 UTC  CROP  P10 P10_c01.jpg scan_box=532,1685,671,1753 size=700x342
2026-12-03 14:56:25 UTC  CROP  P11 P11_c01.jpg scan_box=347,1783,426,1840 size=700x505
2026-12-03 14:56:25 UTC  CROP  P12 P12_c01.jpg scan_box=1029,1738,1133,1797 size=700x397
2026-12-03 14:56:25 UTC  CROP  P13 P13_c01.jpg scan_box=295,1995,922,2109 size=700x127
2026-12-03 14:56:25 UTC  CROP  P14 P14_c01.jpg scan_box=1378,2006,1598,2096 size=700x286
2026-12-03 14:56:25 UTC  CROP  P15 P15_c01.jpg scan_box=361,2194,503,2275 size=700x399
2026-12-03 14:56:48 UTC  CROP  P16 P16_c01.jpg scan_box=15,167,243,617 size=355x700 on=page.jpg
2026-12-03 14:56:48 UTC  CROP  P07 P07_c02.jpg scan_box=1530,1181,1625,1279 size=679x700 on=G02
2026-12-03 14:57:18 UTC  CROP  P16 P16_c02.jpg scan_box=55,370,148,486 size=561x700 on=page.jpg
2026-12-03 14:57:43 UTC  READINGS  places=14 letters=27 seen_sha256=2d11b3c8452d277a25f8c833d5292448b350703ef4f39b4865a6ecf903b85989
2026-12-03 14:59:52 UTC  APPLY  places=14 changed=9 page_sha256=53b5d91232d57429a0c3d2bab14d861b2e86d321edaeaf40de8d66b86d9e07ae answers_sha256=c5a0a7386cd23bafdd5170ef01fe6da5a86c89f67da35a2e8ddf77f4401b9a52 unknown_commands=0
2026-12-03 14:59:52 UTC  DONE  all conditions hold
```
