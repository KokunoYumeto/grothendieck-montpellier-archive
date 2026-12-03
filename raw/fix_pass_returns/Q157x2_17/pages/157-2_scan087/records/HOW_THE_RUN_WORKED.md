# How the run worked: Q157x2_17_157-2_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_17_157-2_087

Page: cote 157-2, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:05 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=24
2026-12-03 15:53:28 UTC  CROP  P03 P03_c01.jpg scan_box=1408,253,1536,316 size=700x345
2026-12-03 15:53:29 UTC  CROP  P05 P05_c01.jpg scan_box=932,622,1203,717 size=700x245
2026-12-03 15:53:29 UTC  CROP  P05 P05_c02.jpg scan_box=992,444,1136,548 size=700x506
2026-12-03 15:53:29 UTC  CROP  P10 P10_c01.jpg scan_box=1363,775,1517,836 size=700x277
2026-12-03 15:53:29 UTC  CROP  P11 P11_c01.jpg scan_box=667,917,731,1039 size=367x700
2026-12-03 15:53:30 UTC  CROP  P11 P11_c02.jpg scan_box=833,903,1365,1021 size=700x155
2026-12-03 15:53:30 UTC  CROP  P13 P13_c01.jpg scan_box=251,1168,374,1261 size=700x529
2026-12-03 15:53:30 UTC  CROP  P16 P16_c01.jpg scan_box=1148,1532,1270,1644 size=700x643
2026-12-03 15:53:30 UTC  CROP  P19 P19_c01.jpg scan_box=1067,1739,1265,1859 size=700x424 on=G05
2026-12-03 15:53:30 UTC  CROP  P21 P21_c01.jpg scan_box=422,1912,726,1995 size=700x191
2026-12-03 15:53:31 UTC  CROP  P24 P24_c01.jpg scan_box=1301,2161,1606,2257 size=700x220
2026-12-03 15:55:17 UTC  READINGS  places=9 letters=9 seen_sha256=97a0be7485a870dbbac3ceed1d54ada2258c32fbb855f09a066c0d561ccfe44b
2026-12-03 15:57:02 UTC  CROP  X01 X01_c01.jpg scan_box=593,1030,756,1124 size=700x404 on=G03
2026-12-03 15:57:02 UTC  CROP  X02 X02_c01.jpg scan_box=392,1177,459,1286 size=430x700 on=G03
2026-12-03 15:57:03 UTC  CROP  X03 X03_c01.jpg scan_box=484,1277,576,1338 size=700x464 on=G03
2026-12-03 16:01:02 UTC  APPLY  places=9 changed=10 page_sha256=d087a7d042091a8fffcb850e38ef1bff30cbe383d5c87023e761a9944964461f answers_sha256=52b9b426dfdef248b60fa850bba9b06a51add90f9b235ab9eac18000e73a504a unknown_commands=0
2026-12-03 16:01:02 UTC  DONE  all conditions hold
2026-12-03 16:01:24 UTC  DONE  all conditions hold
```
