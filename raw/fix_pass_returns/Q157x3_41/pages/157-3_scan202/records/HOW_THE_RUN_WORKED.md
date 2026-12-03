# How the run worked: Q157x3_41_157-3_202

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_41_157-3_202

Page: cote 157-3, scan 202. Written by tools/done.py from out/progress.log, 2026-12-03 18:43:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:39:03 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=23
2026-12-03 18:39:55 UTC  CROP  P01 P01_c01.jpg scan_box=1336,80,1674,185 size=700x217
2026-12-03 18:39:55 UTC  CROP  P06 P06_c01.jpg scan_box=419,773,505,857 size=700x684
2026-12-03 18:39:55 UTC  CROP  P06 P06_c02.jpg scan_box=716,751,892,836 size=700x338
2026-12-03 18:39:55 UTC  CROP  P11 P11_c01.jpg scan_box=514,1081,583,1157 size=636x700
2026-12-03 18:39:56 UTC  CROP  P12 P12_c01.jpg scan_box=1104,1013,1428,1123 size=700x238
2026-12-03 18:39:56 UTC  CROP  P13 P13_c01.jpg scan_box=1146,1135,1424,1214 size=700x199
2026-12-03 18:39:56 UTC  CROP  P16 P16_c01.jpg scan_box=725,1733,934,1854 size=700x405
2026-12-03 18:39:56 UTC  CROP  P17 P17_c01.jpg scan_box=659,1845,893,2020 size=700x524
2026-12-03 18:39:56 UTC  CROP  P18 P18_c01.jpg scan_box=232,2013,447,2102 size=700x290
2026-12-03 18:39:56 UTC  CROP  P19 P19_c01.jpg scan_box=810,1993,1055,2068 size=700x214
2026-12-03 18:39:57 UTC  CROP  P20 P20_c01.jpg scan_box=720,2099,816,2178 size=700x576
2026-12-03 18:39:57 UTC  CROP  P23 P23_c01.jpg scan_box=1332,2200,1599,2313 size=700x296
2026-12-03 18:39:57 UTC  CROP  X01 X01_c01.jpg scan_box=790,1418,995,1497 size=700x270 on=G05
2026-12-03 18:40:55 UTC  READINGS  places=11 letters=11 seen_sha256=2001c59337b2be04a50d77073b5dd7a6a471a2b612ba201699c3eae258c6ab71
2026-12-03 18:42:00 UTC  CROP  P01 P01_c02.jpg scan_box=1578,92,1671,187 size=685x700
2026-12-03 18:42:00 UTC  CROP  X02 X02_c01.jpg scan_box=251,2132,351,2210 size=700x546 on=G06
2026-12-03 18:43:05 UTC  CROP  P09 P09_c01.jpg scan_box=1368,843,1433,911 size=669x700
2026-12-03 18:43:05 UTC  CROP  P10 P10_c01.jpg scan_box=948,954,1016,1024 size=680x700
2026-12-03 18:43:56 UTC  APPLY  places=11 changed=9 page_sha256=0e267b18b6d2b5b090a9df98e679ff02a6b5f699df6e81a9cac6c14d2549d052 answers_sha256=c8a0d06d961731a2f22951ac1ec83d7e527e4de16a5c871d24ca3c75b313319d unknown_commands=0
2026-12-03 18:43:56 UTC  DONE  all conditions hold
```
