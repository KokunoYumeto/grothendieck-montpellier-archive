# How the run worked: Q156x9_16_156-9_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_16_156-9_079

Page: cote 156-9, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 12:09:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 13 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 23 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:59:54 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=30
2026-12-03 12:01:52 UTC  CROP  P01 P01_c01.jpg scan_box=294,133,368,203 size=700x662
2026-12-03 12:01:52 UTC  CROP  P04 P04_c01.jpg scan_box=430,270,729,397 size=700x297
2026-12-03 12:01:52 UTC  CROP  P05 P05_c01.jpg scan_box=247,406,473,486 size=700x248
2026-12-03 12:01:52 UTC  CROP  P06 P06_c01.jpg scan_box=451,504,920,608 size=700x155 on=G02
2026-12-03 12:01:53 UTC  CROP  P06 P06_c02.jpg scan_box=939,500,1349,607 size=700x183 on=G02
2026-12-03 12:01:53 UTC  CROP  P07 P07_c01.jpg scan_box=34,521,471,1077 size=550x700
2026-12-03 12:01:53 UTC  CROP  P08 P08_c01.jpg scan_box=182,654,667,871 size=700x313
2026-12-03 12:01:53 UTC  CROP  P10 P10_c01.jpg scan_box=228,957,324,1060 size=652x700
2026-12-03 12:01:53 UTC  CROP  P11 P11_c01.jpg scan_box=1094,931,1210,1016 size=700x513
2026-12-03 12:01:53 UTC  CROP  P13 P13_c01.jpg scan_box=665,1036,1081,1154 size=700x199
2026-12-03 12:01:54 UTC  CROP  P14 P14_c01.jpg scan_box=379,1175,596,1251 size=700x245
2026-12-03 12:01:54 UTC  CROP  P15 P15_c01.jpg scan_box=430,1321,552,1431 size=700x631
2026-12-03 12:01:54 UTC  CROP  P16 P16_c01.jpg scan_box=954,1232,1213,1361 size=700x349
2026-12-03 12:01:54 UTC  CROP  P17 P17_c01.jpg scan_box=1099,1349,1329,1495 size=700x444
2026-12-03 12:01:54 UTC  CROP  P18 P18_c01.jpg scan_box=270,1516,514,1637 size=700x347
2026-12-03 12:01:54 UTC  CROP  P19 P19_c01.jpg scan_box=725,1478,1121,1591 size=700x200
2026-12-03 12:01:55 UTC  CROP  P21 P21_c01.jpg scan_box=594,1679,773,1780 size=700x395
2026-12-03 12:01:55 UTC  CROP  P22 P22_c01.jpg scan_box=771,1691,903,1794 size=700x546
2026-12-03 12:01:55 UTC  CROP  P23 P23_c01.jpg scan_box=1402,1645,1614,1756 size=700x367
2026-12-03 12:01:55 UTC  CROP  P25 P25_c01.jpg scan_box=285,1859,490,1953 size=700x321 on=G05
2026-12-03 12:01:55 UTC  CROP  P26 P26_c01.jpg scan_box=297,1934,693,2025 size=700x161
2026-12-03 12:01:55 UTC  CROP  P27 P27_c01.jpg scan_box=1039,1918,1139,1983 size=700x455
2026-12-03 12:01:56 UTC  CROP  P28 P28_c01.jpg scan_box=774,2001,1152,2078 size=700x143
2026-12-03 12:01:56 UTC  CROP  P29 P29_c01.jpg scan_box=301,2114,455,2203 size=700x405
2026-12-03 12:01:56 UTC  CROP  P30 P30_c01.jpg scan_box=620,2151,1066,2271 size=700x188
2026-12-03 12:01:56 UTC  CROP  P31 P31_c01.jpg scan_box=3,1745,611,2341 size=700x686
2026-12-03 12:01:56 UTC  CROP  P31 P31_c02.jpg scan_box=511,1334,1234,1874 size=700x523
2026-12-03 12:01:56 UTC  CROP  P32 P32_c01.jpg scan_box=32,493,471,1093 size=512x700 on=G02
2026-12-03 12:01:57 UTC  CROP  P33 P33_c01.jpg scan_box=191,1793,839,2341 size=700x592 on=page.jpg
2026-12-03 12:01:57 UTC  CROP  P33 P33_c02.jpg scan_box=606,1354,1266,1918 size=700x598 on=page.jpg
2026-12-03 12:03:23 UTC  CROP  P31 P31_c03.jpg scan_box=167,1577,663,2201 size=556x700
2026-12-03 12:03:23 UTC  CROP  P32 P32_c02.jpg scan_box=155,1601,647,2237 size=542x700 on=page.jpg
2026-12-03 12:03:23 UTC  CROP  P33 P33_c03.jpg scan_box=574,1538,1070,2089 size=630x700 on=page.jpg
2026-12-03 12:03:23 UTC  CROP  P33 P33_c04.jpg scan_box=846,1182,1322,1746 size=591x700 on=page.jpg
2026-12-03 12:05:25 UTC  READINGS  places=29 letters=52 seen_sha256=10610129641982d811dd193b5644f468e009e02d735b02623648f3483acd91e1
2026-12-03 12:07:36 UTC  CROP  P31 P31_c04.jpg scan_box=38,570,437,1061 size=569x700 on=G02
2026-12-03 12:09:31 UTC  APPLY  places=29 changed=16 page_sha256=d8dea5e2e47eefc4d2308822217bc599bd47a5559b066d8728beafafc3e169cf answers_sha256=cf61dbb138a0e67a7c48a2a06b8f39bf2c71f2789d79f42afd4cfb6ee9272606 unknown_commands=0
2026-12-03 12:09:31 UTC  DONE  all conditions hold
```
