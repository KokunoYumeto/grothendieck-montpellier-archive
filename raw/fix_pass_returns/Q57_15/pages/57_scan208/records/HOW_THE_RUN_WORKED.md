# How the run worked: Q57_15_57_208

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_15_57_208

Page: cote 57, scan 208. Written by tools/done.py from out/progress.log, 2026-12-03 12:24:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:13:24 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=31
2026-12-03 12:15:10 UTC  CROP  P02 P02_c01.jpg scan_box=1055,473,1217,525 size=700x225
2026-12-03 12:15:10 UTC  CROP  P03 P03_c01.jpg scan_box=840,517,1355,620 size=700x140
2026-12-03 12:15:11 UTC  CROP  P04 P04_c01.jpg scan_box=448,712,917,818 size=700x158
2026-12-03 12:15:11 UTC  CROP  P05 P05_c01.jpg scan_box=930,785,1040,868 size=700x528
2026-12-03 12:15:11 UTC  CROP  P06 P06_c01.jpg scan_box=712,858,1104,925 size=700x120
2026-12-03 12:15:11 UTC  CROP  P07 P07_c01.jpg scan_box=1357,857,1498,925 size=700x338
2026-12-03 12:15:11 UTC  CROP  P08 P08_c01.jpg scan_box=1091,911,1660,1008 size=700x119
2026-12-03 12:15:11 UTC  CROP  P09 P09_c01.jpg scan_box=633,1030,773,1095 size=700x325
2026-12-03 12:15:12 UTC  CROP  P10 P10_c01.jpg scan_box=844,1073,1403,1147 size=700x93
2026-12-03 12:15:12 UTC  CROP  P11 P11_c01.jpg scan_box=878,1124,965,1182 size=700x467
2026-12-03 12:15:12 UTC  CROP  P12 P12_c01.jpg scan_box=1214,1116,1353,1196 size=700x403
2026-12-03 12:15:12 UTC  CROP  P13 P13_c01.jpg scan_box=350,1196,687,1272 size=700x158
2026-12-03 12:15:12 UTC  CROP  P15 P15_c01.jpg scan_box=363,1295,444,1358 size=700x544
2026-12-03 12:15:12 UTC  CROP  P16 P16_c01.jpg scan_box=474,1248,814,1376 size=700x264
2026-12-03 12:15:12 UTC  CROP  P17 P17_c01.jpg scan_box=1342,1262,1551,1364 size=700x342
2026-12-03 12:15:13 UTC  CROP  P20 P20_c01.jpg scan_box=1364,1542,1704,1626 size=700x173
2026-12-03 12:15:13 UTC  CROP  P21 P21_c01.jpg scan_box=1504,1626,1627,1721 size=700x541
2026-12-03 12:15:13 UTC  CROP  P22 P22_c01.jpg scan_box=651,1727,790,1814 size=700x438
2026-12-03 12:15:13 UTC  CROP  P23 P23_c01.jpg scan_box=1053,1701,1659,1815 size=700x132
2026-12-03 12:15:13 UTC  CROP  P25 P25_c01.jpg scan_box=1343,1780,1759,1889 size=700x183
2026-12-03 12:15:13 UTC  CROP  P26 P26_c01.jpg scan_box=1438,1884,1740,1952 size=700x158
2026-12-03 12:15:14 UTC  CROP  P28 P28_c01.jpg scan_box=395,2076,554,2131 size=700x242
2026-12-03 12:15:14 UTC  CROP  P30 P30_c01.jpg scan_box=403,2118,520,2177 size=700x353
2026-12-03 12:15:14 UTC  CROP  P32 P32_c01.jpg scan_box=957,69,1288,176 size=700x226 on=G01
2026-12-03 12:15:14 UTC  CROP  P33 P33_c01.jpg scan_box=48,571,336,1071 size=403x700 on=page.jpg
2026-12-03 12:16:54 UTC  READINGS  places=25 letters=50 seen_sha256=c5c48733cc6c13dffb469c122708d02824766fcd7e665ae4caa1aea7ef01ea13
2026-12-03 12:18:32 UTC  CROP  P07 P07_c02.jpg scan_box=1522,846,1719,930 size=700x298 on=G03
2026-12-03 12:18:33 UTC  CROP  P33 P33_c02.jpg scan_box=100,731,252,883 size=700x700 on=page.jpg
2026-12-03 12:23:27 UTC  READINGS  places=25 letters=50 seen_sha256=d706290fe4da481ea9845ebb00bb0bfe90b4ada11802f3316904eab4d354783d
2026-12-03 12:23:28 UTC  APPLY  places=25 changed=14 page_sha256=2bb49f849e62e604431491130c4782b930a59acc4857add216a99bcab4e292cd answers_sha256=bfd27a65e97ad6d4a6770136c858926842a047dc66557e4b39fd5dcd2645006a unknown_commands=0
2026-12-03 12:23:28 UTC  DONE  all conditions hold
2026-12-03 12:24:13 UTC  DONE  all conditions hold
```
