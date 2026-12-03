# How the run worked: Q156x9_05_156-9_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_05_156-9_022

Page: cote 156-9, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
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
| INK | 2 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P13 (none (G05 x0.88)).

## The log

```
2026-12-03 15:11:16 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=16
2026-12-03 15:12:34 UTC  CROP  P01 P01_c01.jpg scan_box=555,149,787,256 size=700x323
2026-12-03 15:12:35 UTC  CROP  P01 P01_c02.jpg scan_box=515,297,840,455 size=700x340
2026-12-03 15:12:35 UTC  CROP  P02 P02_c01.jpg scan_box=521,500,1008,562 size=700x89
2026-12-03 15:12:35 UTC  CROP  P03 P03_c01.jpg scan_box=1356,487,1633,596 size=700x275
2026-12-03 15:12:35 UTC  CROP  P04 P04_c01.jpg scan_box=872,575,1294,698 size=700x204
2026-12-03 15:12:36 UTC  CROP  P04 P04_c02.jpg scan_box=496,578,821,665 size=700x187
2026-12-03 15:12:36 UTC  CROP  P05 P05_c01.jpg scan_box=1037,729,1272,799 size=700x209
2026-12-03 15:12:36 UTC  CROP  P06 P06_c01.jpg scan_box=1322,814,1669,923 size=700x220
2026-12-03 15:12:36 UTC  CROP  P06 P06_c02.jpg scan_box=570,821,1100,914 size=700x123
2026-12-03 15:12:37 UTC  CROP  P07 P07_c01.jpg scan_box=836,1019,1106,1114 size=700x246
2026-12-03 15:12:37 UTC  CROP  P07 P07_c02.jpg scan_box=1246,1009,1552,1300 size=700x666
2026-12-03 15:12:37 UTC  CROP  P08 P08_c01.jpg scan_box=1222,1252,1618,1375 size=700x217
2026-12-03 15:12:37 UTC  CROP  P09 P09_c01.jpg scan_box=723,1483,904,1581 size=700x379
2026-12-03 15:12:38 UTC  CROP  P10 P10_c01.jpg scan_box=645,1601,1292,1715 size=700x123
2026-12-03 15:12:38 UTC  CROP  P11 P11_c01.jpg scan_box=1435,1597,1503,1676 size=603x700
2026-12-03 15:12:38 UTC  CROP  P12 P12_c01.jpg scan_box=901,1713,1492,1820 size=700x127
2026-12-03 15:12:38 UTC  CROP  P14 P14_c01.jpg scan_box=610,2019,1249,2172 size=700x168
2026-12-03 15:12:38 UTC  CROP  P16 P16_c01.jpg scan_box=687,2238,946,2334 size=700x259
2026-12-03 15:13:36 UTC  READINGS  places=14 letters=28 seen_sha256=25e9231d6754741e68e3d5a29b9d891240d3f8d0ea0ff25872a2c7b7d3177117
2026-12-03 15:15:40 UTC  CROP  X01 X01_c01.jpg scan_box=1200,2060,1506,2146 size=700x197 on=G05
2026-12-03 15:17:08 UTC  APPLY  places=14 changed=10 page_sha256=d35eeffb1ddc72dd0b6c9daff09292402b5fec677f5a0437d8730e7f5fa1588e answers_sha256=2324d186b96629efbd70c8ccd9d170ab964cdf4de195ee0881f9350315e05920 unknown_commands=0
2026-12-03 15:17:08 UTC  DONE  all conditions hold
```
