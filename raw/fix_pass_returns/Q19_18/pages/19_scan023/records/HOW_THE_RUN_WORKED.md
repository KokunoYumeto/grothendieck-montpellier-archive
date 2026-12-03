# How the run worked: Q19_18_19_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_18_19_023

Page: cote 19, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 19:06:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 5 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:54:56 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=22
2026-12-03 18:56:10 UTC  CROP  P01 P01_c01.jpg scan_box=552,163,631,210 size=700x416
2026-12-03 18:56:10 UTC  CROP  P02 P02_c01.jpg scan_box=562,217,703,292 size=700x372
2026-12-03 18:56:11 UTC  CROP  P02 P02_c02.jpg scan_box=1175,229,1345,310 size=700x334
2026-12-03 18:56:11 UTC  CROP  P03 P03_c01.jpg scan_box=621,414,885,477 size=700x167
2026-12-03 18:56:11 UTC  CROP  P04 P04_c01.jpg scan_box=320,507,880,688 size=700x226
2026-12-03 18:56:11 UTC  CROP  P05 P05_c01.jpg scan_box=534,771,841,900 size=700x294
2026-12-03 18:56:11 UTC  CROP  P06 P06_c01.jpg scan_box=1154,762,1540,846 size=700x152
2026-12-03 18:56:12 UTC  CROP  P07 P07_c01.jpg scan_box=455,912,524,976 size=700x649
2026-12-03 18:56:12 UTC  CROP  P08 P08_c01.jpg scan_box=1436,813,1650,907 size=700x307
2026-12-03 18:56:12 UTC  CROP  P09 P09_c01.jpg scan_box=496,911,761,985 size=700x195
2026-12-03 18:56:12 UTC  CROP  P10 P10_c01.jpg scan_box=1007,1018,1172,1088 size=700x297
2026-12-03 18:56:12 UTC  CROP  P11 P11_c01.jpg scan_box=679,1088,1075,1171 size=700x147
2026-12-03 18:56:12 UTC  CROP  P12 P12_c01.jpg scan_box=1392,1084,1607,1172 size=700x287
2026-12-03 18:56:12 UTC  CROP  P14 P14_c01.jpg scan_box=810,1270,1354,1379 size=700x140 on=G04
2026-12-03 18:56:13 UTC  CROP  P15 P15_c01.jpg scan_box=319,1420,465,1491 size=700x340
2026-12-03 18:56:13 UTC  CROP  P16 P16_c01.jpg scan_box=467,1463,1233,1555 size=700x84
2026-12-03 18:56:13 UTC  CROP  P17 P17_c01.jpg scan_box=308,1625,383,1703 size=673x700
2026-12-03 18:56:13 UTC  CROP  P18 P18_c01.jpg scan_box=1196,1616,1341,1686 size=700x338
2026-12-03 18:56:13 UTC  CROP  P19 P19_c01.jpg scan_box=1081,1806,1221,1876 size=700x350
2026-12-03 18:56:13 UTC  CROP  P20 P20_c01.jpg scan_box=1227,1804,1431,1873 size=700x237
2026-12-03 18:56:13 UTC  CROP  P21 P21_c01.jpg scan_box=610,1923,771,1998 size=700x326
2026-12-03 18:56:14 UTC  CROP  P22 P22_c01.jpg scan_box=346,2069,987,2123 size=700x59
2026-12-03 18:56:14 UTC  CROP  P23 P23_c01.jpg scan_box=0,856,345,1308 size=534x700 on=page.jpg
2026-12-03 18:56:14 UTC  CROP  P23 P23_c02.jpg scan_box=212,659,580,1020 size=700x687 on=page.jpg
2026-12-03 18:57:26 UTC  CROP  P23 P23_c03.jpg scan_box=0,663,588,1346 size=603x700 on=page.jpg
2026-12-03 18:57:43 UTC  CROP  P23 P23_c04.jpg scan_box=0,1076,311,1429 size=617x700 on=page.jpg
2026-12-03 18:59:28 UTC  READINGS  places=23 letters=45 seen_sha256=7b8e2ddd91c0d4cb7e520575ee028317014650fe04054ea1f0683940f2182195
2026-12-03 19:04:33 UTC  APPLY  places=23 changed=13 page_sha256=486b1d8aee8f7bea268f6d5e13b0f1667d1f8e05e3fb93854a977ca75524bc84 answers_sha256=07482d3bc8bc58ad36f72d3c180661c3b238d26724c4e029934bc4c3ae167e18 unknown_commands=0
2026-12-03 19:04:33 UTC  DONE  all conditions hold
2026-12-03 19:06:18 UTC  DONE  all conditions hold
```
