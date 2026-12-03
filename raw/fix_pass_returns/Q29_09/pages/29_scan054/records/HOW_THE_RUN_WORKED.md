# How the run worked: Q29_09_29_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_09_29_054

Page: cote 29, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 14:41:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:35:02 UTC  PLACES  places=25 pictures=5 his=3 placed_by_map=35
2026-12-03 14:36:15 UTC  CROP  P02 P02_c01.jpg scan_box=1217,268,1610,363 size=700x169
2026-12-03 14:36:16 UTC  CROP  P02 P02_c02.jpg scan_box=330,358,642,476 size=700x265
2026-12-03 14:36:16 UTC  CROP  P04 P04_c01.jpg scan_box=923,390,1009,460 size=700x570
2026-12-03 14:36:16 UTC  CROP  P05 P05_c01.jpg scan_box=1165,367,1298,443 size=700x400
2026-12-03 14:36:16 UTC  CROP  P10 P10_c01.jpg scan_box=549,633,868,744 size=700x244
2026-12-03 14:36:16 UTC  CROP  P12 P12_c01.jpg scan_box=1443,712,1594,805 size=700x431
2026-12-03 14:36:16 UTC  CROP  P13 P13_c01.jpg scan_box=320,967,421,1049 size=700x568
2026-12-03 14:36:16 UTC  CROP  P14 P14_c01.jpg scan_box=433,964,541,1045 size=700x525
2026-12-03 14:36:17 UTC  CROP  P15 P15_c01.jpg scan_box=857,918,1264,1027 size=700x187
2026-12-03 14:36:17 UTC  CROP  P16 P16_c01.jpg scan_box=1278,922,1373,988 size=700x486
2026-12-03 14:36:17 UTC  CROP  P18 P18_c01.jpg scan_box=336,1353,477,1449 size=700x477
2026-12-03 14:36:17 UTC  CROP  P19 P19_c01.jpg scan_box=705,1303,839,1394 size=700x475
2026-12-03 14:36:17 UTC  CROP  P20 P20_c01.jpg scan_box=1398,1252,1545,1372 size=700x571
2026-12-03 14:36:18 UTC  CROP  P21 P21_c01.jpg scan_box=343,1428,650,1529 size=700x230
2026-12-03 14:36:18 UTC  CROP  P22 P22_c01.jpg scan_box=837,1467,1102,1571 size=700x275
2026-12-03 14:36:18 UTC  CROP  P23 P23_c01.jpg scan_box=1480,1463,1641,1535 size=700x313
2026-12-03 14:36:18 UTC  CROP  P25 P25_c01.jpg scan_box=656,1543,1099,1659 size=700x183
2026-12-03 14:36:18 UTC  CROP  P26 P26_c01.jpg scan_box=352,1680,586,1767 size=700x260
2026-12-03 14:36:18 UTC  CROP  P28 P28_c01.jpg scan_box=538,1836,639,1921 size=700x589
2026-12-03 14:36:19 UTC  CROP  P29 P29_c01.jpg scan_box=1239,1766,1340,1857 size=700x631
2026-12-03 14:36:19 UTC  CROP  P30 P30_c01.jpg scan_box=608,1979,930,2060 size=700x176
2026-12-03 14:36:19 UTC  CROP  P31 P31_c01.jpg scan_box=1041,1948,1109,2019 size=670x700
2026-12-03 14:36:19 UTC  CROP  P32 P32_c01.jpg scan_box=1572,1944,1647,2008 size=700x597
2026-12-03 14:36:19 UTC  CROP  P33 P33_c01.jpg scan_box=933,2026,1108,2089 size=700x252
2026-12-03 14:36:19 UTC  CROP  P34 P34_c01.jpg scan_box=1238,2012,1497,2072 size=700x162
2026-12-03 14:36:20 UTC  CROP  P35 P35_c01.jpg scan_box=983,2073,1078,2128 size=700x405
2026-12-03 14:38:04 UTC  CROP  P28 P28_c02.jpg scan_box=533,1802,632,1901 size=700x700
2026-12-03 14:38:46 UTC  READINGS  places=25 letters=47 seen_sha256=4720879f638290a3d986ce019bfdb71923d7db151e34c5cc54b0442f529d78d2
2026-12-03 14:41:47 UTC  APPLY  places=25 changed=10 page_sha256=e2d5ba1ce95c83406d458cbf0ccfc7a8eb99433c0178afb0abaa3f4e5b377215 answers_sha256=7fab392824f5baacdcfbe487b48e7a859f8b5f32bf60d93d3af4fb4b7bd75a99 unknown_commands=0
2026-12-03 14:41:47 UTC  DONE  all conditions hold
```
