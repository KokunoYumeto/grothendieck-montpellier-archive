# How the run worked: P79_14_79_188

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_14_79_188

Page: cote 79, scan 188. Written by tools/done.py from out/progress.log, 2026-12-01 18:40:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:34:22 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=21
2026-12-01 18:35:19 UTC  CROP  P01 P01_c01.jpg scan_box=414,52,611,146 size=700x334
2026-12-01 18:35:19 UTC  CROP  P02 P02_c01.jpg scan_box=513,182,667,259 size=700x350
2026-12-01 18:35:20 UTC  CROP  P03 P03_c01.jpg scan_box=955,281,1039,337 size=700x467
2026-12-01 18:35:21 UTC  CROP  P06 P06_c01.jpg scan_box=519,469,933,570 size=700x171
2026-12-01 18:35:23 UTC  CROP  P08 P08_c01.jpg scan_box=1663,149,1669,247 size=43x700
2026-12-01 18:35:23 UTC  CROP  P09 P09_c01.jpg scan_box=856,724,996,815 size=700x455
2026-12-01 18:35:24 UTC  CROP  P09 P09_c02.jpg scan_box=1183,694,1302,793 size=700x582
2026-12-01 18:35:25 UTC  CROP  P10 P10_c01.jpg scan_box=693,1009,1168,1153 size=700x212
2026-12-01 18:35:25 UTC  CROP  P10 P10_c02.jpg scan_box=996,874,1432,1027 size=700x246
2026-12-01 18:35:26 UTC  CROP  P11 P11_c01.jpg scan_box=340,1317,586,1401 size=700x239
2026-12-01 18:35:27 UTC  CROP  P12 P12_c01.jpg scan_box=748,1471,1184,1605 size=700x215
2026-12-01 18:35:27 UTC  CROP  P12 P12_c02.jpg scan_box=901,1393,1177,1492 size=700x251
2026-12-01 18:35:28 UTC  CROP  P15 P15_c01.jpg scan_box=814,1949,1099,2037 size=700x216
2026-12-01 18:35:28 UTC  CROP  P18 P18_c01.jpg scan_box=1169,1979,1318,2076 size=700x456
2026-12-01 18:35:29 UTC  CROP  P19 P19_c01.jpg scan_box=1220,2068,1321,2143 size=700x520
2026-12-01 18:35:29 UTC  CROP  P20 P20_c01.jpg scan_box=1306,2055,1420,2140 size=700x522
2026-12-01 18:35:30 UTC  CROP  P21 P21_c01.jpg scan_box=1417,2130,1615,2213 size=700x293
2026-12-01 18:36:21 UTC  CROP  P08 P08_c02.jpg scan_box=1446,512,1648,601 size=700x308
2026-12-01 18:36:21 UTC  CROP  P09 P09_c03.jpg scan_box=759,738,864,825 size=700x580
2026-12-01 18:37:26 UTC  READINGS  places=14 letters=28 seen_sha256=0124a774f99ffbcb85b6f88c5126dfde760e5fa32f9e092e369fbbe349641c4c
2026-12-01 18:40:25 UTC  APPLY  places=14 changed=7 page_sha256=94a687da5fe01cf051f9c9b1b2e757d3d52032d68b58d3793ceb49bbd16200f4 answers_sha256=7942314ac21ed3af20bbf0426ec4956259dbdf90bf1910053595777153486ade unknown_commands=0
2026-12-01 18:40:26 UTC  DONE  all conditions hold
```
