# How the run worked: Q161x5_02_161-5_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x5_02_161-5_024

Page: cote 161-5, scan 24. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:26:35 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=15
2026-12-03 08:27:04 UTC  CROP  P01 P01_c01.jpg scan_box=608,23,821,95 size=700x237
2026-12-03 08:27:04 UTC  CROP  P02 P02_c01.jpg scan_box=890,19,1096,100 size=700x275
2026-12-03 08:27:05 UTC  CROP  P04 P04_c01.jpg scan_box=814,101,877,150 size=700x544
2026-12-03 08:27:05 UTC  CROP  P07 P07_c01.jpg scan_box=1253,259,1434,352 size=700x360
2026-12-03 08:27:05 UTC  CROP  P09 P09_c01.jpg scan_box=1462,368,1691,443 size=700x229
2026-12-03 08:27:05 UTC  CROP  P11 P11_c01.jpg scan_box=980,470,1059,535 size=700x576
2026-12-03 08:27:05 UTC  CROP  P12 P12_c01.jpg scan_box=1414,474,1621,539 size=700x220
2026-12-03 08:27:05 UTC  CROP  P13 P13_c01.jpg scan_box=412,529,614,618 size=700x308
2026-12-03 08:27:05 UTC  CROP  P14 P14_c01.jpg scan_box=1486,540,1550,592 size=700x569
2026-12-03 08:27:06 UTC  CROP  X01 X01_c01.jpg scan_box=1022,92,1394,160 size=700x128 on=G01
2026-12-03 08:27:59 UTC  READINGS  places=9 letters=14 seen_sha256=05dc042f8d236adc873fdf6c36cbdc323a0dc52b216f247c1e22ef327f39cece
2026-12-03 08:28:43 UTC  APPLY  places=9 changed=7 page_sha256=a5a6e49df7db68be5b14b0c54e0432cb64e25e7c26506fc92424c82c770f3408 answers_sha256=2d81b1895f3e29ea0779a3525164d9032570f8f37c866b1a4715993d7c4e4f93 unknown_commands=0
2026-12-03 08:28:43 UTC  DONE  all conditions hold
```
