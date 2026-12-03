# How the run worked: Q156x8_20_156-8_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_20_156-8_101

Page: cote 156-8, scan 101. Written by tools/done.py from out/progress.log, 2026-12-03 12:40:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:35:12 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=22
2026-12-03 12:36:20 UTC  CROP  P02 P02_c01.jpg scan_box=793,12,1099,78 size=700x151
2026-12-03 12:36:20 UTC  CROP  P04 P04_c01.jpg scan_box=1013,205,1154,306 size=700x501
2026-12-03 12:36:21 UTC  CROP  P06 P06_c01.jpg scan_box=983,331,1308,497 size=700x358
2026-12-03 12:36:21 UTC  CROP  P06 P06_c02.jpg scan_box=1312,391,1543,602 size=700x639
2026-12-03 12:36:21 UTC  CROP  P08 P08_c01.jpg scan_box=722,861,1041,958 size=700x213
2026-12-03 12:36:22 UTC  CROP  P10 P10_c01.jpg scan_box=1335,1159,1645,1288 size=700x291
2026-12-03 12:36:22 UTC  CROP  P12 P12_c01.jpg scan_box=720,1492,1031,1595 size=700x232
2026-12-03 12:36:23 UTC  CROP  P12 P12_c02.jpg scan_box=1124,1605,1507,1701 size=700x175
2026-12-03 12:36:23 UTC  CROP  P14 P14_c01.jpg scan_box=616,1857,845,1948 size=700x278
2026-12-03 12:36:23 UTC  CROP  P15 P15_c01.jpg scan_box=616,1934,1101,2021 size=700x126
2026-12-03 12:36:24 UTC  CROP  P17 P17_c01.jpg scan_box=1258,2007,1640,2112 size=700x192
2026-12-03 12:36:24 UTC  CROP  P18 P18_c01.jpg scan_box=831,2107,1000,2183 size=700x315
2026-12-03 12:36:25 UTC  CROP  P19 P19_c01.jpg scan_box=1521,2171,1659,2243 size=700x365
2026-12-03 12:36:25 UTC  CROP  P20 P20_c01.jpg scan_box=983,2247,1267,2334 size=700x214
2026-12-03 12:36:25 UTC  CROP  P21 P21_c01.jpg scan_box=1400,2253,1534,2319 size=700x345
2026-12-03 12:36:26 UTC  CROP  P22 P22_c01.jpg scan_box=1527,2249,1655,2327 size=700x427
2026-12-03 12:37:29 UTC  CROP  X01 X01_c01.jpg scan_box=310,95,461,201 size=700x491 on=G01
2026-12-03 12:37:58 UTC  READINGS  places=14 letters=27 seen_sha256=0546ddf55efbbbc2fd0c788cd2a11b4fc26e61766b8ceddd6a6e45bb70153b1d
2026-12-03 12:40:28 UTC  APPLY  places=14 changed=6 page_sha256=5dbbe8af97e50a63556a8c46b0b73a7dfdbee7f13c7bf270022153fb6b2345cb answers_sha256=96dec39c1c7b617c7b8eabe6cf23f02f64b32f00a073db33072412b35d59e308 unknown_commands=0
2026-12-03 12:40:29 UTC  DONE  all conditions hold
```
