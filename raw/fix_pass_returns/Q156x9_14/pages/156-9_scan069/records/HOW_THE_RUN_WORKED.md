# How the run worked: Q156x9_14_156-9_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_14_156-9_069

Page: cote 156-9, scan 69. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:30 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=17
2026-12-03 15:22:35 UTC  CROP  P01 P01_c01.jpg scan_box=850,87,926,203 size=459x700
2026-12-03 15:22:35 UTC  CROP  P01 P01_c02.jpg scan_box=448,232,631,352 size=700x459
2026-12-03 15:22:36 UTC  CROP  P01 P01_c03.jpg scan_box=841,267,972,350 size=700x444
2026-12-03 15:22:37 UTC  CROP  P02 P02_c01.jpg scan_box=642,387,755,447 size=700x372
2026-12-03 15:22:37 UTC  CROP  P03 P03_c01.jpg scan_box=677,649,886,738 size=700x298
2026-12-03 15:22:38 UTC  CROP  P03 P03_c02.jpg scan_box=1475,706,1667,791 size=700x310
2026-12-03 15:22:39 UTC  CROP  P04 P04_c01.jpg scan_box=627,1045,1072,1152 size=700x168
2026-12-03 15:22:40 UTC  CROP  P05 P05_c01.jpg scan_box=1159,1142,1349,1225 size=700x306
2026-12-03 15:22:40 UTC  CROP  P06 P06_c01.jpg scan_box=1052,1260,1221,1357 size=700x402
2026-12-03 15:22:41 UTC  CROP  P07 P07_c01.jpg scan_box=467,1355,717,1466 size=700x311
2026-12-03 15:22:42 UTC  CROP  P07 P07_c02.jpg scan_box=1075,1355,1222,1428 size=700x348
2026-12-03 15:22:42 UTC  CROP  P08 P08_c01.jpg scan_box=247,1433,672,1508 size=700x124
2026-12-03 15:22:43 UTC  CROP  P09 P09_c01.jpg scan_box=350,1511,506,1593 size=700x368
2026-12-03 15:22:44 UTC  CROP  P10 P10_c01.jpg scan_box=459,1561,974,1680 size=700x162
2026-12-03 15:22:45 UTC  CROP  P11 P11_c01.jpg scan_box=816,1631,980,1721 size=700x384
2026-12-03 15:22:46 UTC  CROP  P12 P12_c01.jpg scan_box=230,1776,516,1878 size=700x250
2026-12-03 15:22:46 UTC  CROP  P15 P15_c01.jpg scan_box=447,2027,597,2172 size=700x677
2026-12-03 15:22:47 UTC  CROP  P15 P15_c02.jpg scan_box=885,2067,1184,2187 size=700x281
2026-12-03 15:22:48 UTC  CROP  P16 P16_c01.jpg scan_box=557,2234,690,2310 size=700x400
2026-12-03 15:22:49 UTC  CROP  P17 P17_c01.jpg scan_box=623,2298,1207,2347 size=700x59
2026-12-03 15:22:50 UTC  CROP  P18 P18_c01.jpg scan_box=18,1598,445,2020 size=700x692 on=G04
2026-12-03 15:22:51 UTC  CROP  P19 P19_c01.jpg scan_box=1311,1995,1610,2211 size=700x506 on=G04
2026-12-03 15:24:26 UTC  CROP  P07 P07_c03.jpg scan_box=730,1402,914,1455 size=700x202
2026-12-03 15:24:26 UTC  CROP  P17 P17_c02.jpg scan_box=1277,2297,1555,2345 size=700x121
2026-12-03 15:24:27 UTC  CROP  P18 P18_c02.jpg scan_box=223,1690,427,1842 size=700x522 on=G04
2026-12-03 15:25:25 UTC  READINGS  places=17 letters=33 seen_sha256=76ac135c84a12ac2cce28fa910fd6b305cbb03f46f4d374ca56dc1da06b3a086
2026-12-03 15:27:35 UTC  CROP  X01 X01_c01.jpg scan_box=1123,1731,1204,1803 size=700x622 on=G04
2026-12-03 15:29:26 UTC  APPLY  places=17 changed=11 page_sha256=05c6b09a44da394231dcbd786d44a65cc1f6a0f192879fba961a40148bb7120f answers_sha256=11ce00b7a9a24d79cdcceda18b64174d0c0503bb1d202b06cc82739a86bf0ac7 unknown_commands=0
2026-12-03 15:29:26 UTC  DONE  all conditions hold
```
