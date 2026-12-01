# How the run worked: FIXA84_77_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA84_77_105

Page: cote 77, scan 105. Written by tools/done.py from out/progress.log, 2026-12-01 15:32:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:53:25 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=0
2026-12-01 10:53:55 UTC  CROP  P01 P01_c01.jpg scan_box=988,158,1281,224 size=700x158
2026-12-01 10:53:56 UTC  CROP  P02 P02_c01.jpg scan_box=640,219,1068,415 size=700x321
2026-12-01 10:53:56 UTC  CROP  P04 P04_c01.jpg scan_box=581,751,839,846 size=700x258
2026-12-01 10:53:57 UTC  CROP  P06 P06_c01.jpg scan_box=588,1001,646,1041 size=700x483 on=G03
2026-12-01 10:53:57 UTC  CROP  P09 P09_c01.jpg scan_box=672,1360,796,1481 size=700x683
2026-12-01 10:53:58 UTC  CROP  P09 P09_c02.jpg scan_box=1159,1343,1385,1458 size=700x356
2026-12-01 10:53:58 UTC  CROP  P10 P10_c01.jpg scan_box=1296,1516,1359,1577 size=700x678
2026-12-01 10:53:59 UTC  CROP  P11 P11_c01.jpg scan_box=632,1808,1020,1925 size=700x211
2026-12-01 10:53:59 UTC  CROP  P11 P11_c02.jpg scan_box=993,1802,1468,1888 size=700x127
2026-12-01 10:54:00 UTC  CROP  P12 P12_c01.jpg scan_box=505,1986,596,2062 size=700x585
2026-12-01 10:54:00 UTC  CROP  P13 P13_c01.jpg scan_box=767,2073,836,2163 size=537x700
2026-12-01 10:54:01 UTC  CROP  P14 P14_c01.jpg scan_box=498,2158,774,2330 size=700x436 on=page.jpg
2026-12-01 10:54:01 UTC  CROP  P14 P14_c02.jpg scan_box=757,2134,1101,2314 size=700x366 on=page.jpg
2026-12-01 10:54:02 UTC  CROP  P14 P14_c03.jpg scan_box=1204,2142,1655,2302 size=700x248 on=page.jpg
2026-12-01 10:54:29 UTC  CROP  P14 P14_c04.jpg scan_box=638,2190,714,2262 size=700x663 on=page.jpg
2026-12-01 10:54:30 UTC  CROP  P14 P14_c05.jpg scan_box=869,2134,997,2266 size=679x700 on=page.jpg
2026-12-01 10:54:30 UTC  CROP  P14 P14_c06.jpg scan_box=1491,2154,1643,2258 size=700x479 on=page.jpg
2026-12-01 10:54:30 UTC  CROP  P04 P04_c02.jpg scan_box=795,746,1473,845 size=700x102
2026-12-01 10:54:31 UTC  CROP  P01 P01_c02.jpg scan_box=255,163,460,229 size=700x225
2026-12-01 10:54:31 UTC  CROP  P11 P11_c03.jpg scan_box=705,1866,762,1928 size=644x700
2026-12-01 10:54:32 UTC  CROP  P05 P05_c01.jpg scan_box=1485,748,1676,851 size=700x377
2026-12-01 10:54:32 UTC  CROP  P08 P08_c01.jpg scan_box=224,1271,680,1352 size=700x124
2026-12-01 10:54:56 UTC  READINGS  places=14 letters=26 seen_sha256=a69b10bef6c78868caef6c381a85000dcf5b879593b3cc9820773e519feef33e
2026-12-01 10:55:54 UTC  APPLY  places=14 changed=6 page_sha256=b3b1ba67b143fcae51ccc3394e1c4d2b6302ad73bbfd22f11c4328ca07a6f091 answers_sha256=a9d6cf29f5b7d733c5b2937ca7144c58619fa3a9fc30977e77c6d942f8ea1315 unknown_commands=0
2026-12-01 10:56:04 UTC  DONE  all conditions hold
2026-12-01 15:32:28 UTC  DONE  all conditions hold
```
