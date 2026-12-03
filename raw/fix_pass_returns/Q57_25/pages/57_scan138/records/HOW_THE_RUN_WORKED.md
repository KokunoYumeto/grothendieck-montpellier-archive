# How the run worked: Q57_25_57_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_25_57_138

Page: cote 57, scan 138. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:04 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=17
2026-12-03 15:18:37 UTC  CROP  P01 P01_c01.jpg scan_box=255,79,479,158 size=700x247
2026-12-03 15:18:37 UTC  CROP  P03 P03_c01.jpg scan_box=404,420,777,501 size=700x152
2026-12-03 15:18:38 UTC  CROP  P03 P03_c02.jpg scan_box=789,426,1294,514 size=700x122
2026-12-03 15:18:38 UTC  CROP  P04 P04_c01.jpg scan_box=209,670,379,754 size=700x346
2026-12-03 15:18:38 UTC  CROP  P05 P05_c01.jpg scan_box=627,791,821,876 size=700x307
2026-12-03 15:18:38 UTC  CROP  P06 P06_c01.jpg scan_box=542,899,857,985 size=700x191
2026-12-03 15:18:38 UTC  CROP  P06 P06_c02.jpg scan_box=867,899,1307,1003 size=700x165
2026-12-03 15:18:39 UTC  CROP  P07 P07_c01.jpg scan_box=1179,1057,1322,1150 size=700x455
2026-12-03 15:18:39 UTC  CROP  P08 P08_c01.jpg scan_box=252,1325,421,1423 size=700x406
2026-12-03 15:18:39 UTC  CROP  P09 P09_c01.jpg scan_box=977,1318,1311,1419 size=700x212
2026-12-03 15:18:39 UTC  CROP  P10 P10_c01.jpg scan_box=262,1459,391,1531 size=700x391
2026-12-03 15:18:39 UTC  CROP  P11 P11_c01.jpg scan_box=968,1420,1183,1507 size=700x283
2026-12-03 15:18:40 UTC  CROP  P12 P12_c01.jpg scan_box=856,1544,1150,1613 size=700x164
2026-12-03 15:18:40 UTC  CROP  P13 P13_c01.jpg scan_box=1165,1520,1386,1605 size=700x269
2026-12-03 15:18:40 UTC  CROP  P15 P15_c01.jpg scan_box=532,1724,915,1799 size=700x137
2026-12-03 15:18:41 UTC  CROP  P16 P16_c01.jpg scan_box=296,1794,706,1892 size=700x167
2026-12-03 15:20:18 UTC  READINGS  places=14 letters=26 seen_sha256=72a5473fa7170b2074797d2c6aa809f3e2485cbab40a81541db0bf14dc5e5abb
2026-12-03 15:22:33 UTC  CROP  X01 X01_c01.jpg scan_box=213,158,539,266 size=700x232 on=G01
2026-12-03 15:22:33 UTC  CROP  X02 X02_c01.jpg scan_box=1378,197,1659,284 size=700x217 on=G01
2026-12-03 15:22:34 UTC  CROP  X03 X03_c01.jpg scan_box=656,1554,739,1627 size=700x616 on=G04
2026-12-03 15:26:45 UTC  APPLY  places=14 changed=8 page_sha256=719a69716a457693b40ee7c5b570bb27403e75c6100d480efd46252601bb9d63 answers_sha256=82e15c8325c11641240e1001c05d969e58592c8bb956fff06e8a501bc24c98b9 unknown_commands=0
2026-12-03 15:26:45 UTC  DONE  all conditions hold
2026-12-03 15:32:29 UTC  DONE  all conditions hold
```
