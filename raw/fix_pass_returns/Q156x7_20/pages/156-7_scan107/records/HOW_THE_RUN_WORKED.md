# How the run worked: Q156x7_20_156-7_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_20_156-7_107

Page: cote 156-7, scan 107. Written by tools/done.py from out/progress.log, 2026-12-03 12:16:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:08:46 UTC  PLACES  places=21 pictures=4 his=1 placed_by_map=22
2026-12-03 12:10:05 UTC  CROP  P01 P01_c01.jpg scan_box=1204,182,1532,269 size=700x186
2026-12-03 12:10:06 UTC  CROP  P02 P02_c01.jpg scan_box=1113,256,1201,348 size=670x700
2026-12-03 12:10:06 UTC  CROP  P03 P03_c01.jpg scan_box=802,485,890,566 size=700x644
2026-12-03 12:10:06 UTC  CROP  P04 P04_c01.jpg scan_box=1071,367,1495,468 size=700x167
2026-12-03 12:10:07 UTC  CROP  P05 P05_c01.jpg scan_box=933,650,1426,757 size=700x152
2026-12-03 12:10:07 UTC  CROP  P06 P06_c01.jpg scan_box=249,986,353,1072 size=700x579
2026-12-03 12:10:08 UTC  CROP  P07 P07_c01.jpg scan_box=717,904,970,1044 size=700x387
2026-12-03 12:10:08 UTC  CROP  P08 P08_c01.jpg scan_box=818,1015,1250,1128 size=700x183
2026-12-03 12:10:08 UTC  CROP  P09 P09_c01.jpg scan_box=693,1085,1086,1193 size=700x192
2026-12-03 12:10:09 UTC  CROP  P10 P10_c01.jpg scan_box=260,1347,443,1442 size=700x363
2026-12-03 12:10:09 UTC  CROP  P11 P11_c01.jpg scan_box=1221,1435,1560,1568 size=700x275
2026-12-03 12:10:09 UTC  CROP  P13 P13_c01.jpg scan_box=409,1681,495,1780 size=608x700
2026-12-03 12:10:10 UTC  CROP  P14 P14_c01.jpg scan_box=556,1761,647,1838 size=700x592
2026-12-03 12:10:10 UTC  CROP  P15 P15_c01.jpg scan_box=996,1801,1413,1897 size=700x161
2026-12-03 12:10:11 UTC  CROP  P16 P16_c01.jpg scan_box=312,1987,412,2071 size=700x588
2026-12-03 12:10:11 UTC  CROP  P17 P17_c01.jpg scan_box=989,1953,1070,2035 size=691x700
2026-12-03 12:10:12 UTC  CROP  P18 P18_c01.jpg scan_box=1272,1953,1382,2036 size=700x528
2026-12-03 12:10:12 UTC  CROP  P19 P19_c01.jpg scan_box=1129,2167,1362,2273 size=700x318
2026-12-03 12:10:12 UTC  CROP  P20 P20_c01.jpg scan_box=1099,2252,1213,2318 size=700x405
2026-12-03 12:10:13 UTC  CROP  P22 P22_c01.jpg scan_box=1480,2218,1659,2334 size=700x454
2026-12-03 12:10:13 UTC  CROP  P23 P23_c01.jpg scan_box=3,826,175,1517 size=174x700 on=page.jpg
2026-12-03 12:10:13 UTC  CROP  P23 P23_c02.jpg scan_box=11,327,175,878 size=208x700 on=page.jpg
2026-12-03 12:12:06 UTC  READINGS  places=21 letters=39 seen_sha256=431efed5528cb8cae5cb090e2916621b820b66bf8577a8fb38488eb5a39b6fd3
2026-12-03 12:13:41 UTC  CROP  X01 X01_c01.jpg scan_box=753,7,933,112 size=700x408 on=page.jpg
2026-12-03 12:13:42 UTC  CROP  X02 X02_c01.jpg scan_box=1140,1286,1227,1376 size=677x700 on=G03
2026-12-03 12:13:42 UTC  CROP  P21 P21_c01.jpg scan_box=1364,2238,1450,2308 size=700x570 on=G04
2026-12-03 12:13:43 UTC  CROP  P05 P05_c02.jpg scan_box=255,683,368,772 size=700x551
2026-12-03 12:16:40 UTC  APPLY  places=21 changed=15 page_sha256=e3d8cbcbab05fea1b83140562a8e9f816114c992c82239a2351b508e62ae4849 answers_sha256=09fb3889ec7ceac6842aff4370ec7661f2d6c810c518a42bcfd0f0424106e2da unknown_commands=0
2026-12-03 12:16:41 UTC  DONE  all conditions hold
```
