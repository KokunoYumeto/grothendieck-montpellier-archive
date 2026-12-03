# How the run worked: Q156x9_20_156-9_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_20_156-9_098

Page: cote 156-9, scan 98. Written by tools/done.py from out/progress.log, 2026-12-03 14:17:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:11:46 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=23
2026-12-03 14:13:06 UTC  CROP  P01 P01_c01.jpg scan_box=332,83,509,145 size=700x245
2026-12-03 14:13:06 UTC  CROP  P04 P04_c01.jpg scan_box=773,172,1378,281 size=700x126
2026-12-03 14:13:06 UTC  CROP  P06 P06_c01.jpg scan_box=856,413,1338,508 size=700x138
2026-12-03 14:13:06 UTC  CROP  P07 P07_c01.jpg scan_box=811,507,1125,609 size=700x227
2026-12-03 14:13:06 UTC  CROP  P08 P08_c01.jpg scan_box=754,617,1026,709 size=700x237
2026-12-03 14:13:06 UTC  CROP  P09 P09_c01.jpg scan_box=1183,603,1507,700 size=700x210
2026-12-03 14:13:07 UTC  CROP  P10 P10_c01.jpg scan_box=661,803,921,889 size=700x232
2026-12-03 14:13:07 UTC  CROP  P11 P11_c01.jpg scan_box=801,835,1341,970 size=700x175
2026-12-03 14:13:07 UTC  CROP  P12 P12_c01.jpg scan_box=591,945,1111,1055 size=700x148
2026-12-03 14:13:07 UTC  CROP  P16 P16_c01.jpg scan_box=539,1342,719,1419 size=700x299
2026-12-03 14:13:07 UTC  CROP  P18 P18_c01.jpg scan_box=1265,1469,1664,1580 size=700x195
2026-12-03 14:13:07 UTC  CROP  P19 P19_c01.jpg scan_box=338,1652,625,1742 size=700x220
2026-12-03 14:13:08 UTC  CROP  P20 P20_c01.jpg scan_box=635,1752,837,1825 size=700x253
2026-12-03 14:13:08 UTC  CROP  P20 P20_c02.jpg scan_box=620,1830,1285,1944 size=700x120
2026-12-03 14:13:08 UTC  CROP  P20 P20_c03.jpg scan_box=1386,1825,1668,1916 size=700x226
2026-12-03 14:13:08 UTC  CROP  P21 P21_c01.jpg scan_box=722,2033,1364,2126 size=700x101
2026-12-03 14:13:08 UTC  CROP  P22 P22_c01.jpg scan_box=994,2113,1244,2186 size=700x204
2026-12-03 14:13:08 UTC  CROP  P23 P23_c01.jpg scan_box=815,2180,971,2266 size=700x386
2026-12-03 14:13:09 UTC  CROP  P23 P23_c02.jpg scan_box=1150,2154,1668,2260 size=700x143
2026-12-03 14:14:19 UTC  READINGS  places=18 letters=31 seen_sha256=316fd8c2aa59ef4379d187a6159ac9bf0e39959603beb68aab6602ed16a24955
2026-12-03 14:15:34 UTC  CROP  P04 P04_c02.jpg scan_box=710,172,793,251 size=700x666
2026-12-03 14:15:34 UTC  CROP  P17 P17_c01.jpg scan_box=1015,1294,1270,1394 size=700x275
2026-12-03 14:15:34 UTC  CROP  P18 P18_c02.jpg scan_box=657,1543,805,1606 size=700x298
2026-12-03 14:15:34 UTC  CROP  P20 P20_c04.jpg scan_box=1529,1796,1685,1948 size=700x682 on=page.jpg
2026-12-03 14:17:24 UTC  APPLY  places=18 changed=15 page_sha256=25f925c8bb892b5b90c16b18450e00c38f9566e13fcc7d11eb5bcbaa47baa44c answers_sha256=34430ff46af9289905befa1e8ea10f3842ba815e6ac844b07aa5f35a0ce045db unknown_commands=0
2026-12-03 14:17:24 UTC  DONE  all conditions hold
```
