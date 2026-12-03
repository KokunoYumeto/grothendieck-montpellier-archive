# How the run worked: Q64_20_64_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_20_64_055

Page: cote 64, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: P29 (none (G04 x0.63)).

## The log

```
2026-12-03 15:08:45 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=32
2026-12-03 15:10:42 UTC  CROP  P02 P02_c01.jpg scan_box=1358,87,1430,144 size=700x554
2026-12-03 15:10:42 UTC  CROP  P03 P03_c01.jpg scan_box=1488,93,1591,146 size=700x360
2026-12-03 15:10:43 UTC  CROP  P05 P05_c01.jpg scan_box=1027,433,1118,526 size=685x700
2026-12-03 15:10:43 UTC  CROP  P06 P06_c01.jpg scan_box=284,587,467,682 size=700x363
2026-12-03 15:10:43 UTC  CROP  P12 P12_c01.jpg scan_box=632,1022,984,1139 size=700x233
2026-12-03 15:10:43 UTC  CROP  P13 P13_c01.jpg scan_box=381,1166,475,1239 size=700x544
2026-12-03 15:10:44 UTC  CROP  P14 P14_c01.jpg scan_box=1279,1083,1377,1171 size=700x629
2026-12-03 15:10:44 UTC  CROP  P15 P15_c01.jpg scan_box=862,1177,1092,1305 size=700x390
2026-12-03 15:10:44 UTC  CROP  P18 P18_c01.jpg scan_box=275,1454,443,1584 size=700x542
2026-12-03 15:10:44 UTC  CROP  P22 P22_c01.jpg scan_box=806,1617,926,1698 size=700x472 on=G04
2026-12-03 15:10:44 UTC  CROP  P23 P23_c01.jpg scan_box=232,1735,643,1884 size=700x254 on=M01
2026-12-03 15:10:45 UTC  CROP  P25 P25_c01.jpg scan_box=758,1692,1172,1827 size=700x228 on=M01
2026-12-03 15:10:45 UTC  CROP  P25 P25_c02.jpg scan_box=1167,1679,1370,1828 size=700x514 on=M01
2026-12-03 15:10:45 UTC  CROP  P26 P26_c01.jpg scan_box=1366,1735,1644,1840 size=700x264 on=M01
2026-12-03 15:11:25 UTC  CROP  P27 P27_c01.jpg scan_box=613,1863,1084,1995 size=700x196 on=M01
2026-12-03 15:11:25 UTC  CROP  P27 P27_c02.jpg scan_box=1087,1830,1620,1981 size=700x198 on=M01
2026-12-03 15:11:26 UTC  CROP  P27 P27_c03.jpg scan_box=386,1949,868,2053 size=700x151 on=M01
2026-12-03 15:11:26 UTC  CROP  P30 P30_c01.jpg scan_box=640,2138,1033,2264 size=700x224 on=M01
2026-12-03 15:11:26 UTC  CROP  P30 P30_c02.jpg scan_box=1094,2071,1428,2212 size=700x296 on=M01
2026-12-03 15:11:27 UTC  CROP  P31 P31_c01.jpg scan_box=467,2235,691,2336 size=700x316
2026-12-03 15:11:27 UTC  CROP  P33 P33_c01.jpg scan_box=10,1899,472,2219 size=700x485 on=M01
2026-12-03 15:11:27 UTC  CROP  P33 P33_c02.jpg scan_box=111,1909,386,2056 size=700x374 on=M01
2026-12-03 15:12:52 UTC  CROP  P32 P32_c01.jpg scan_box=1551,2233,1658,2321 size=700x576
2026-12-03 15:12:53 UTC  READINGS  places=21 letters=42 seen_sha256=02ded8a5ffafe6079fa57b195f427d513e2ac01ec11173f8a86982ed41281050
2026-12-03 15:17:20 UTC  APPLY  places=21 changed=13 page_sha256=85286afd462f746b0f01cecfbfcbd686c1fe36e8789a20c82bce50f2be6a1597 answers_sha256=7a14a82b79cda96a05ef32fb7f3f7e865a9170455a4db0ef7d8c09cfb95f45fc unknown_commands=0
2026-12-03 15:17:29 UTC  DONE  all conditions hold
2026-12-03 15:23:27 UTC  DONE  all conditions hold
```
