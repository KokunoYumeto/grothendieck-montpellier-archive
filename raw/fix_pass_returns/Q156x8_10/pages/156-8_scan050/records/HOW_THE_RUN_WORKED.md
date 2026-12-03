# How the run worked: Q156x8_10_156-8_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_10_156-8_050

Page: cote 156-8, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 19:31:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:24:09 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=36
2026-12-03 19:25:13 UTC  CROP  P01 P01_c01.jpg scan_box=617,78,831,160 size=700x268
2026-12-03 19:25:13 UTC  CROP  P03 P03_c01.jpg scan_box=259,302,366,380 size=700x510
2026-12-03 19:25:13 UTC  CROP  P04 P04_c01.jpg scan_box=635,282,826,351 size=700x253
2026-12-03 19:25:13 UTC  CROP  P05 P05_c01.jpg scan_box=1275,266,1344,333 size=700x680
2026-12-03 19:25:13 UTC  CROP  P10 P10_c01.jpg scan_box=1436,722,1584,810 size=700x416
2026-12-03 19:25:14 UTC  CROP  P12 P12_c01.jpg scan_box=720,907,969,1078 size=700x481
2026-12-03 19:25:14 UTC  CROP  P13 P13_c01.jpg scan_box=269,1193,573,1321 size=700x295
2026-12-03 19:25:14 UTC  CROP  P14 P14_c01.jpg scan_box=818,1295,1066,1424 size=700x364
2026-12-03 19:25:14 UTC  CROP  P15 P15_c01.jpg scan_box=299,1487,712,1574 size=700x147
2026-12-03 19:25:14 UTC  CROP  P15 P15_c02.jpg scan_box=779,1450,1109,1532 size=700x174
2026-12-03 19:25:14 UTC  CROP  P16 P16_c01.jpg scan_box=1456,1414,1658,1517 size=700x357
2026-12-03 19:25:14 UTC  CROP  P17 P17_c01.jpg scan_box=780,1506,1171,1636 size=700x233
2026-12-03 19:25:41 UTC  CROP  P19 P19_c01.jpg scan_box=333,1815,428,1874 size=700x435
2026-12-03 19:25:41 UTC  CROP  P20 P20_c01.jpg scan_box=827,1702,1098,1840 size=700x356
2026-12-03 19:25:41 UTC  CROP  P21 P21_c01.jpg scan_box=509,1821,940,1899 size=700x127
2026-12-03 19:25:42 UTC  CROP  P22 P22_c01.jpg scan_box=1309,1757,1421,1831 size=700x462
2026-12-03 19:25:42 UTC  CROP  P23 P23_c01.jpg scan_box=660,1868,744,1934 size=700x550
2026-12-03 19:25:42 UTC  CROP  P24 P24_c01.jpg scan_box=879,1916,1014,1981 size=700x337
2026-12-03 19:25:42 UTC  CROP  P25 P25_c01.jpg scan_box=1188,1881,1332,1959 size=700x379
2026-12-03 19:25:42 UTC  CROP  P26 P26_c01.jpg scan_box=319,2015,432,2081 size=700x409
2026-12-03 19:25:42 UTC  CROP  P30 P30_c01.jpg scan_box=1310,2060,1600,2140 size=700x193
2026-12-03 19:25:43 UTC  CROP  P32 P32_c01.jpg scan_box=774,2125,1575,2240 size=700x100
2026-12-03 19:25:43 UTC  CROP  P35 P35_c01.jpg scan_box=898,2237,995,2315 size=700x563
2026-12-03 19:25:43 UTC  CROP  P37 P37_c01.jpg scan_box=709,3,841,76 size=700x387
2026-12-03 19:26:19 UTC  CROP  P24 P24_c02.jpg scan_box=696,1916,885,2002 size=700x319
2026-12-03 19:26:20 UTC  CROP  P35 P35_c02.jpg scan_box=891,2232,1035,2310 size=700x379
2026-12-03 19:26:56 UTC  READINGS  places=23 letters=43 seen_sha256=745520a8c4251d415e8f62ef0eb5b04e0ff1bf71c5a7eedc189c167d67eb627d
2026-12-03 19:28:19 UTC  CROP  P14 P14_c02.jpg scan_box=663,1317,797,1402 size=700x444
2026-12-03 19:28:20 UTC  CROP  X01 X01_c01.jpg scan_box=412,871,552,954 size=700x415 on=G02
2026-12-03 19:28:20 UTC  CROP  P37 P37_c02.jpg scan_box=1170,1414,1659,1529 size=700x165 on=G03
2026-12-03 19:31:17 UTC  APPLY  places=23 changed=11 page_sha256=0da066853833c178d275840a33d1fc7dc3ea4bc7b0e4471839be74cec530fc4c answers_sha256=0b22519a8b097b63512be9eff9841e25ee49f94773f336a394decc92229c39da unknown_commands=0
2026-12-03 19:31:17 UTC  DONE  all conditions hold
```
