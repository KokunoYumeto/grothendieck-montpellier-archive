# How the run worked: FIXB04_70_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB04_70_046

Page: cote 70, scan 46. Written by tools/done.py from out/progress.log, 2026-12-01 15:49:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:33:06 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=12
2026-12-01 15:33:21 UTC  CROP  P04 P04_c01.jpg scan_box=625,298,752,399 size=700x557
2026-12-01 15:33:22 UTC  CROP  P06 P06_c01.jpg scan_box=816,431,931,524 size=700x566
2026-12-01 15:33:22 UTC  CROP  P06 P06_c02.jpg scan_box=1037,422,1384,523 size=700x204
2026-12-01 15:33:22 UTC  CROP  P12 P12_c01.jpg scan_box=432,1010,853,1143 size=700x221
2026-12-01 15:33:23 UTC  CROP  P12 P12_c02.jpg scan_box=840,942,1181,1097 size=700x318
2026-12-01 15:33:24 UTC  CROP  P12 P12_c03.jpg scan_box=1153,992,1546,1143 size=700x269
2026-12-01 15:33:25 UTC  CROP  P12 P12_c04.jpg scan_box=1530,982,1663,1128 size=638x700
2026-12-01 15:33:27 UTC  CROP  P13 P13_c01.jpg scan_box=400,1175,506,1285 size=675x700
2026-12-01 15:33:29 UTC  CROP  P14 P14_c01.jpg scan_box=915,1179,1419,1299 size=700x167
2026-12-01 15:33:30 UTC  CROP  P15 P15_c01.jpg scan_box=127,1279,583,1391 size=700x172
2026-12-01 15:33:30 UTC  CROP  P16 P16_c01.jpg scan_box=1023,1550,1177,1618 size=700x309
2026-12-01 15:33:31 UTC  CROP  P17 P17_c01.jpg scan_box=398,1690,499,1791 size=700x700
2026-12-01 15:33:31 UTC  CROP  P18 P18_c01.jpg scan_box=1323,1961,1580,2112 size=700x411
2026-12-01 15:33:32 UTC  CROP  P20 P20_c01.jpg scan_box=572,2242,777,2334 size=700x314
2026-12-01 15:33:32 UTC  CROP  P21 P21_c01.jpg scan_box=965,2253,1199,2339 size=700x257
2026-12-01 15:33:33 UTC  CROP  P22 P22_c01.jpg scan_box=1352,2236,1641,2344 size=700x262
2026-12-01 15:36:22 UTC  CROP  P15 P15_c02.jpg scan_box=169,1321,257,1387 size=700x525
2026-12-01 15:36:25 UTC  CROP  P21 P21_c02.jpg scan_box=1024,2274,1097,2321 size=700x451
2026-12-01 15:36:27 UTC  CROP  P22 P22_c02.jpg scan_box=1494,2280,1546,2336 size=650x700
2026-12-01 15:36:55 UTC  READINGS  places=12 letters=18 seen_sha256=046f10b02f88b193ca275aae5de36bd4bf0cee3bd281285a16c561bd24338c9d
2026-12-01 15:37:13 UTC  CROP  P12 P12_c05.jpg scan_box=1548,981,1663,1089 size=700x657
2026-12-01 15:37:15 UTC  CROP  P12 P12_c06.jpg scan_box=1140,979,1368,1149 size=700x522
2026-12-01 15:38:00 UTC  APPLY  places=12 changed=5 page_sha256=c3bbf015de2176c77a79fa8874a8e72259d4361b813a9d25692a41da3aeb8815 answers_sha256=54591f60a0db7b9721595ba753637521d2b4367121133ea2c3c0a8a6296d353e unknown_commands=0
2026-12-01 15:38:26 UTC  DONE  all conditions hold
2026-12-01 15:49:21 UTC  DONE  all conditions hold
```
