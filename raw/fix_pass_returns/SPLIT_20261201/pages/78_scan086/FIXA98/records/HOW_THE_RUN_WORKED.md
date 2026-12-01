# How the run worked: FIXA98_78_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA98_78_086

Page: cote 78, scan 86. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:12:49 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-01 15:13:10 UTC  CROP  P01 P01_c01.jpg scan_box=408,133,502,244 size=593x700
2026-12-01 15:13:11 UTC  CROP  P01 P01_c02.jpg scan_box=241,187,344,244 size=700x387
2026-12-01 15:13:12 UTC  CROP  P02 P02_c01.jpg scan_box=359,283,446,367 size=700x676
2026-12-01 15:13:12 UTC  CROP  P03 P03_c01.jpg scan_box=825,389,928,455 size=700x449
2026-12-01 15:13:13 UTC  CROP  P04 P04_c01.jpg scan_box=410,609,551,693 size=700x417
2026-12-01 15:13:14 UTC  CROP  P05 P05_c01.jpg scan_box=926,695,1047,770 size=700x434
2026-12-01 15:13:14 UTC  CROP  P06 P06_c01.jpg scan_box=1364,685,1461,773 size=700x635
2026-12-01 15:13:15 UTC  CROP  P07 P07_c01.jpg scan_box=281,957,637,1053 size=700x189
2026-12-01 15:13:16 UTC  CROP  P08 P08_c01.jpg scan_box=884,1059,1079,1167 size=700x388
2026-12-01 15:13:17 UTC  CROP  P09 P09_c01.jpg scan_box=1468,1187,1597,1292 size=700x570
2026-12-01 15:13:18 UTC  CROP  P15 P15_c01.jpg scan_box=916,2180,1087,2262 size=700x336
2026-12-01 15:13:19 UTC  CROP  P16 P16_c01.jpg scan_box=1230,2186,1392,2256 size=700x302
2026-12-01 15:13:20 UTC  CROP  P07 P07_c02.jpg scan_box=430,1413,988,1521 size=700x135 on=page.jpg
2026-12-01 15:13:21 UTC  CROP  P07 P07_c03.jpg scan_box=705,1516,1084,1652 size=700x251 on=page.jpg
2026-12-01 15:13:47 UTC  READINGS  places=11 letters=15 seen_sha256=3b8c2c1598c6ceb8eb865bd6a97c449bb463f2218e31623c0a57f9018effeb8d
2026-12-01 15:14:37 UTC  APPLY  places=11 changed=1 page_sha256=b626f19717d95ec683caeaf76cc4edfb1ad8f0ff85558489a9b8a505fdb86574 answers_sha256=6fa15c6ffa1528deb0d36cd587fbef1b7bed08e6ea56b33e007523bff4f37a8c unknown_commands=0
2026-12-01 15:14:37 UTC  DONE  all conditions hold
2026-12-01 15:38:51 UTC  DONE  all conditions hold
```
