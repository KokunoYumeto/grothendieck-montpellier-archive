# How the run worked: Q29_11_29_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_11_29_064

Page: cote 29, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 14:57:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:52:14 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=16
2026-12-03 14:53:01 UTC  CROP  P01 P01_c01.jpg scan_box=271,27,362,137 size=579x700
2026-12-03 14:53:02 UTC  CROP  P01 P01_c02.jpg scan_box=349,145,555,234 size=700x302
2026-12-03 14:53:02 UTC  CROP  P06 P06_c01.jpg scan_box=1175,400,1541,512 size=700x214
2026-12-03 14:53:02 UTC  CROP  P07 P07_c01.jpg scan_box=203,665,577,734 size=700x129
2026-12-03 14:53:02 UTC  CROP  P08 P08_c01.jpg scan_box=1473,645,1599,740 size=700x528
2026-12-03 14:53:03 UTC  CROP  P09 P09_c01.jpg scan_box=1368,752,1591,846 size=700x295
2026-12-03 14:53:03 UTC  CROP  P10 P10_c01.jpg scan_box=533,976,797,1090 size=700x302
2026-12-03 14:53:03 UTC  CROP  P11 P11_c01.jpg scan_box=1029,1013,1296,1089 size=700x199
2026-12-03 14:53:03 UTC  CROP  P13 P13_c01.jpg scan_box=1512,1005,1703,1084 size=700x290
2026-12-03 14:53:03 UTC  CROP  P14 P14_c01.jpg scan_box=213,1116,319,1180 size=700x423
2026-12-03 14:53:04 UTC  CROP  P16 P16_c01.jpg scan_box=1255,1178,1407,1270 size=700x424
2026-12-03 14:53:57 UTC  CROP  P06 P06_c02.jpg scan_box=167,489,259,565 size=700x578
2026-12-03 14:53:58 UTC  CROP  P01 P01_c03.jpg scan_box=364,23,565,102 size=700x275
2026-12-03 14:54:29 UTC  READINGS  places=10 letters=19 seen_sha256=b570ed45d6a0ceb03149988f35888b905a18ce4ce45aa0813ac15e177948709b
2026-12-03 14:57:01 UTC  APPLY  places=10 changed=6 page_sha256=b350c562c200baf586c1f489724c50c473913fab5a143e6e4e56e0047f6daf46 answers_sha256=c0e70e70700489b20dcb62d50532edbaec89edd4ae82340ca45305cd940ed1d1 unknown_commands=0
2026-12-03 14:57:01 UTC  DONE  all conditions hold
```
