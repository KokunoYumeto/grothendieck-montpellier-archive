# How the run worked: Q157x5_33_157-5_168

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_33_157-5_168

Page: cote 157-5, scan 168. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:46 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=16
2026-12-03 15:59:11 UTC  CROP  P02 P02_c01.jpg scan_box=897,494,1067,615 size=700x498
2026-12-03 15:59:11 UTC  CROP  P02 P02_c02.jpg scan_box=723,671,908,795 size=700x469
2026-12-03 15:59:11 UTC  CROP  P03 P03_c01.jpg scan_box=1156,655,1602,827 size=700x270
2026-12-03 15:59:12 UTC  CROP  P04 P04_c01.jpg scan_box=1034,786,1168,901 size=700x601
2026-12-03 15:59:12 UTC  CROP  P07 P07_c01.jpg scan_box=1275,1093,1510,1239 size=700x435
2026-12-03 15:59:12 UTC  CROP  P09 P09_c01.jpg scan_box=515,1539,826,1660 size=700x272
2026-12-03 15:59:12 UTC  CROP  P10 P10_c01.jpg scan_box=632,1597,913,1740 size=700x356
2026-12-03 15:59:12 UTC  CROP  P11 P11_c01.jpg scan_box=547,1767,727,1853 size=700x334 on=G04
2026-12-03 15:59:13 UTC  CROP  P12 P12_c01.jpg scan_box=1283,1933,1526,2045 size=700x323
2026-12-03 15:59:13 UTC  CROP  P13 P13_c01.jpg scan_box=1083,1991,1614,2147 size=700x206
2026-12-03 15:59:13 UTC  CROP  P14 P14_c01.jpg scan_box=487,2179,674,2275 size=700x359
2026-12-03 15:59:13 UTC  CROP  P15 P15_c01.jpg scan_box=1358,2180,1444,2270 size=669x700
2026-12-03 15:59:13 UTC  CROP  P16 P16_c01.jpg scan_box=1491,2173,1587,2259 size=700x627
2026-12-03 15:59:14 UTC  CROP  P17 P17_c01.jpg scan_box=12,264,412,716 size=619x700 on=page.jpg
2026-12-03 16:01:55 UTC  READINGS  places=12 letters=12 seen_sha256=e2ee34b81ca87fa675c70533951d6d2b9ac8f985ac11f12e62149f5b6b984d96
2026-12-03 16:05:04 UTC  CROP  X01 X01_c01.jpg scan_box=324,1096,451,1175 size=700x435 on=G03
2026-12-03 16:05:04 UTC  CROP  P01 P01_c01.jpg scan_box=1125,201,1171,285 size=383x700 on=G01
2026-12-03 16:05:45 UTC  CROP  X02 X02_c01.jpg scan_box=1122,167,1253,280 size=700x604 on=G01
2026-12-03 16:06:56 UTC  APPLY  places=12 changed=12 page_sha256=29874f2fc75352e6b39320523ff67bed9a22af2a24970cb04490de75def13aa2 answers_sha256=af72085b45b23332a0df5cf7c5f94483de79448733aa98218e311b9b81028ea5 unknown_commands=0
2026-12-03 16:06:56 UTC  DONE  all conditions hold
2026-12-03 16:25:56 UTC  DONE  all conditions hold
```
