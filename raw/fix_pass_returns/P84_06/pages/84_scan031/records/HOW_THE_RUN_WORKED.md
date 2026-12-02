# How the run worked: P84_06_84_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_06_84_031

Page: cote 84, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 08:07:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:48 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=26
2026-12-01 18:43:28 UTC  CROP  P01 P01_c01.jpg scan_box=729,46,925,107 size=700x218
2026-12-01 18:43:29 UTC  CROP  P02 P02_c01.jpg scan_box=1126,110,1413,226 size=700x283
2026-12-01 18:43:29 UTC  CROP  P02 P02_c02.jpg scan_box=1458,184,1659,245 size=700x212
2026-12-01 18:43:30 UTC  CROP  P03 P03_c01.jpg scan_box=1168,268,1284,323 size=700x332
2026-12-01 18:43:30 UTC  CROP  P05 P05_c01.jpg scan_box=1036,309,1200,425 size=700x495
2026-12-01 18:43:31 UTC  CROP  P06 P06_c01.jpg scan_box=248,487,347,565 size=700x552
2026-12-01 18:43:31 UTC  CROP  P09 P09_c01.jpg scan_box=737,851,933,922 size=700x254
2026-12-01 18:43:31 UTC  CROP  P10 P10_c01.jpg scan_box=216,1112,357,1196 size=700x417
2026-12-01 18:43:32 UTC  CROP  P11 P11_c01.jpg scan_box=535,1084,665,1173 size=700x479
2026-12-01 18:43:32 UTC  CROP  P12 P12_c01.jpg scan_box=715,1092,967,1162 size=700x194
2026-12-01 18:43:33 UTC  CROP  P13 P13_c01.jpg scan_box=357,1229,437,1292 size=700x551
2026-12-01 18:43:33 UTC  CROP  P16 P16_c01.jpg scan_box=939,1448,1047,1540 size=700x596
2026-12-01 18:43:34 UTC  CROP  P18 P18_c01.jpg scan_box=920,1650,1198,1729 size=700x199
2026-12-01 18:43:35 UTC  CROP  P19 P19_c01.jpg scan_box=1284,1611,1491,1719 size=700x365
2026-12-01 18:43:36 UTC  CROP  P21 P21_c01.jpg scan_box=1212,1722,1309,1790 size=700x491
2026-12-01 18:43:37 UTC  CROP  P22 P22_c01.jpg scan_box=1313,1715,1660,1797 size=700x165
2026-12-01 18:43:37 UTC  CROP  P23 P23_c01.jpg scan_box=862,1806,983,1913 size=700x619
2026-12-01 18:43:38 UTC  CROP  P23 P23_c02.jpg scan_box=979,1800,1205,1984 size=700x570
2026-12-01 18:43:38 UTC  CROP  P24 P24_c01.jpg scan_box=299,2009,537,2091 size=700x241
2026-12-01 18:43:38 UTC  CROP  P25 P25_c01.jpg scan_box=889,1983,1085,2143 size=700x571
2026-12-01 18:43:39 UTC  CROP  P25 P25_c02.jpg scan_box=1145,1977,1276,2089 size=700x598
2026-12-01 18:43:39 UTC  CROP  P26 P26_c01.jpg scan_box=812,2200,984,2320 size=700x488
2026-12-01 18:43:39 UTC  CROP  P26 P26_c02.jpg scan_box=1039,2183,1209,2300 size=700x482
2026-12-02 08:04:26 UTC  READINGS  places=23 letters=46 seen_sha256=dc83dae118c52f644ba38961671cfef901ca6e3cffb802e15477d8b375b74c1d
2026-12-02 08:07:24 UTC  APPLY  places=23 changed=9 page_sha256=42cf42eb34c83c1524a3117927d4e5e92766569704148112795fff4ab79b9551 answers_sha256=e6b79d326804134e1020f003c6c27755d3f0407d0dda63adcd7cb4dea65591ba unknown_commands=0
2026-12-02 08:07:24 UTC  DONE  all conditions hold
```
