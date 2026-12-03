# How the run worked: Q137_15_137_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_15_137_073

Page: cote 137, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |

Changed without a close-up: X02 (none (G01 x1.00)).

## The log

```
2026-12-03 15:04:11 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=34
2026-12-03 15:06:04 UTC  CROP  P01 P01_c01.jpg scan_box=1093,158,1303,234 size=700x253
2026-12-03 15:06:04 UTC  CROP  P01 P01_c02.jpg scan_box=254,259,540,332 size=700x179
2026-12-03 15:06:05 UTC  CROP  P02 P02_c01.jpg scan_box=861,241,1271,317 size=700x130
2026-12-03 15:06:05 UTC  CROP  P03 P03_c01.jpg scan_box=885,295,991,392 size=700x641
2026-12-03 15:06:05 UTC  CROP  P05 P05_c01.jpg scan_box=1143,400,1388,477 size=700x220
2026-12-03 15:06:05 UTC  CROP  P07 P07_c01.jpg scan_box=573,553,926,648 size=700x188 on=G02
2026-12-03 15:06:05 UTC  CROP  P08 P08_c01.jpg scan_box=958,557,1260,645 size=700x204
2026-12-03 15:06:06 UTC  CROP  P09 P09_c01.jpg scan_box=1017,654,1307,734 size=700x193
2026-12-03 15:06:06 UTC  CROP  P10 P10_c01.jpg scan_box=432,915,662,990 size=700x228
2026-12-03 15:06:06 UTC  CROP  P11 P11_c01.jpg scan_box=671,903,1265,986 size=700x98
2026-12-03 15:06:06 UTC  CROP  P12 P12_c01.jpg scan_box=682,974,981,1058 size=700x197
2026-12-03 15:06:06 UTC  CROP  P13 P13_c01.jpg scan_box=311,1015,996,1096 size=700x83
2026-12-03 15:06:07 UTC  CROP  P14 P14_c01.jpg scan_box=768,1077,923,1153 size=700x343
2026-12-03 15:06:07 UTC  CROP  P15 P15_c01.jpg scan_box=1089,1066,1240,1152 size=700x399
2026-12-03 15:06:07 UTC  CROP  P17 P17_c01.jpg scan_box=1211,1135,1401,1223 size=700x324
2026-12-03 15:06:07 UTC  CROP  P18 P18_c01.jpg scan_box=330,1245,468,1319 size=700x375
2026-12-03 15:06:07 UTC  CROP  P19 P19_c01.jpg scan_box=566,1245,833,1329 size=700x220
2026-12-03 15:06:07 UTC  CROP  P20 P20_c01.jpg scan_box=1025,1234,1130,1315 size=700x540
2026-12-03 15:06:08 UTC  CROP  P21 P21_c01.jpg scan_box=329,1334,469,1403 size=700x345
2026-12-03 15:06:08 UTC  CROP  P22 P22_c01.jpg scan_box=1267,1304,1404,1382 size=700x399
2026-12-03 15:06:08 UTC  CROP  P22 P22_c02.jpg scan_box=342,1394,573,1499 size=700x318
2026-12-03 15:06:08 UTC  CROP  P23 P23_c01.jpg scan_box=782,1390,1031,1472 size=700x231
2026-12-03 15:06:08 UTC  CROP  P24 P24_c01.jpg scan_box=356,1601,506,1670 size=700x322 on=G05
2026-12-03 15:06:09 UTC  CROP  P26 P26_c01.jpg scan_box=1015,1621,1384,1733 size=700x212
2026-12-03 15:06:09 UTC  CROP  P27 P27_c01.jpg scan_box=497,1716,1096,1786 size=700x82
2026-12-03 15:06:09 UTC  CROP  P28 P28_c01.jpg scan_box=844,1769,1136,1840 size=700x170
2026-12-03 15:06:09 UTC  CROP  P29 P29_c01.jpg scan_box=1125,1769,1343,1839 size=700x225 on=G05
2026-12-03 15:06:09 UTC  CROP  P30 P30_c01.jpg scan_box=874,1897,1076,1975 size=700x270
2026-12-03 15:06:10 UTC  CROP  P32 P32_c01.jpg scan_box=641,1994,899,2072 size=700x212 on=G05
2026-12-03 15:06:10 UTC  CROP  P33 P33_c01.jpg scan_box=561,2040,1005,2150 size=700x173
2026-12-03 15:06:10 UTC  CROP  P34 P34_c01.jpg scan_box=991,2032,1395,2161 size=700x224
2026-12-03 15:08:33 UTC  READINGS  places=29 letters=57 seen_sha256=c3eccd7b16d26db39276424843235cc9a724a8b92ba47070e8098119ab2f0e8b
2026-12-03 15:12:04 UTC  CROP  X01 X01_c01.jpg scan_box=1062,1060,1179,1150 size=700x538 on=G03
2026-12-03 15:13:48 UTC  APPLY  places=29 changed=20 page_sha256=4720dac627e03ca3cdbe7210aeb50c9fcdc45589e1f8f432f90155b055533757 answers_sha256=c26962e117db46f409c745904c43683137e35fc5a94784cd2998e211c065a8e8 unknown_commands=0
2026-12-03 15:13:48 UTC  DONE  all conditions hold
2026-12-03 15:17:32 UTC  DONE  all conditions hold
2026-12-03 15:25:52 UTC  DONE  all conditions hold
```
