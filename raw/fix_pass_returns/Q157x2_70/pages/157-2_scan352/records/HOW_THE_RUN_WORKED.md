# How the run worked: Q157x2_70_157-2_352

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_70_157-2_352

Page: cote 157-2, scan 352. Written by tools/done.py from out/progress.log, 2026-12-03 15:42:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:44 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=42
2026-12-03 15:36:14 UTC  CROP  P01 P01_c01.jpg scan_box=907,90,1124,161 size=700x229
2026-12-03 15:36:14 UTC  CROP  P01 P01_c02.jpg scan_box=1123,20,1295,80 size=700x244
2026-12-03 15:36:14 UTC  CROP  P02 P02_c01.jpg scan_box=288,184,400,232 size=700x300
2026-12-03 15:36:15 UTC  CROP  P05 P05_c01.jpg scan_box=1024,167,1135,215 size=700x303
2026-12-03 15:36:15 UTC  CROP  P07 P07_c01.jpg scan_box=399,394,453,448 size=700x700
2026-12-03 15:36:15 UTC  CROP  P08 P08_c01.jpg scan_box=806,368,1032,428 size=700x186
2026-12-03 15:36:15 UTC  CROP  P12 P12_c01.jpg scan_box=887,747,1197,849 size=700x230
2026-12-03 15:36:16 UTC  CROP  P14 P14_c01.jpg scan_box=643,895,820,961 size=700x261
2026-12-03 15:36:16 UTC  CROP  P15 P15_c01.jpg scan_box=941,869,1027,948 size=700x643
2026-12-03 15:36:16 UTC  CROP  P17 P17_c01.jpg scan_box=460,977,778,1076 size=700x218
2026-12-03 15:36:17 UTC  CROP  P18 P18_c01.jpg scan_box=909,956,1146,1037 size=700x239
2026-12-03 15:36:17 UTC  CROP  P20 P20_c01.jpg scan_box=379,1129,975,1226 size=700x114
2026-12-03 15:36:17 UTC  CROP  P28 P28_c01.jpg scan_box=1310,1473,1648,1560 size=700x180
2026-12-03 15:36:17 UTC  CROP  P35 P35_c01.jpg scan_box=717,2021,1113,2107 size=700x152
2026-12-03 15:36:18 UTC  CROP  P37 P37_c01.jpg scan_box=955,2093,1269,2181 size=700x196
2026-12-03 15:36:18 UTC  CROP  P38 P38_c01.jpg scan_box=1361,2098,1434,2175 size=664x700
2026-12-03 15:36:18 UTC  CROP  P39 P39_c01.jpg scan_box=676,2177,743,2266 size=527x700
2026-12-03 15:36:19 UTC  CROP  P41 P41_c01.jpg scan_box=453,2265,557,2322 size=700x384
2026-12-03 15:36:19 UTC  CROP  P42 P42_c01.jpg scan_box=354,2311,452,2344 size=700x236
2026-12-03 15:38:46 UTC  READINGS  places=18 letters=18 seen_sha256=d6406f80a9855160a99db37fffcc3893875f4e497319a66c553e23352ae16a87
2026-12-03 15:40:48 UTC  CROP  X01 X01_c01.jpg scan_box=1175,962,1637,1089 size=700x192 on=G03
2026-12-03 15:40:48 UTC  CROP  X02 X02_c01.jpg scan_box=1266,1205,1394,1282 size=700x421 on=G04
2026-12-03 15:42:24 UTC  APPLY  places=18 changed=15 page_sha256=c8836fa5f92b129f3dcad3ba37898609433a443e0365b06162859a533ee8919b answers_sha256=58527724ce72a64b79d2d7f8789c950183adc281f0ba8d1669f3e599b8c58479 unknown_commands=0
2026-12-03 15:42:24 UTC  DONE  all conditions hold
2026-12-03 15:42:42 UTC  DONE  all conditions hold
```
