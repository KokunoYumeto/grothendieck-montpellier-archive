# How the run worked: Q1_44_1_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_44_1_050

Page: cote 1, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:52:00 UTC  PLACES  places=21 pictures=5 his=2 placed_by_map=29
2026-12-02 08:53:28 UTC  CROP  P01 P01_c01.jpg scan_box=254,196,700,300 size=700x163
2026-12-02 08:53:28 UTC  CROP  P01 P01_c02.jpg scan_box=698,425,1021,498 size=700x158
2026-12-02 08:53:28 UTC  CROP  P02 P02_c01.jpg scan_box=257,469,720,556 size=700x132
2026-12-02 08:53:28 UTC  CROP  P03 P03_c01.jpg scan_box=696,482,779,552 size=700x590
2026-12-02 08:53:29 UTC  CROP  P04 P04_c01.jpg scan_box=693,588,783,654 size=700x513
2026-12-02 08:53:29 UTC  CROP  P06 P06_c01.jpg scan_box=926,665,1053,759 size=700x518
2026-12-02 08:53:29 UTC  CROP  P07 P07_c01.jpg scan_box=417,749,732,820 size=700x158
2026-12-02 08:53:29 UTC  CROP  P09 P09_c01.jpg scan_box=572,856,675,907 size=700x347
2026-12-02 08:53:29 UTC  CROP  P10 P10_c01.jpg scan_box=846,990,1157,1093 size=700x232
2026-12-02 08:53:30 UTC  CROP  P10 P10_c02.jpg scan_box=1181,987,1380,1072 size=700x299
2026-12-02 08:53:30 UTC  CROP  P11 P11_c01.jpg scan_box=1327,1080,1531,1164 size=700x288
2026-12-02 08:53:30 UTC  CROP  P12 P12_c01.jpg scan_box=868,1327,1175,1437 size=700x251
2026-12-02 08:53:30 UTC  CROP  P13 P13_c01.jpg scan_box=382,1436,542,1510 size=700x324
2026-12-02 08:53:30 UTC  CROP  P15 P15_c01.jpg scan_box=966,1425,1097,1492 size=700x358
2026-12-02 08:53:30 UTC  CROP  P16 P16_c01.jpg scan_box=1225,1546,1453,1604 size=700x178
2026-12-02 08:53:31 UTC  CROP  P17 P17_c01.jpg scan_box=926,1594,1161,1673 size=700x235
2026-12-02 08:53:31 UTC  CROP  P19 P19_c01.jpg scan_box=974,1665,1097,1704 size=700x222
2026-12-02 08:53:31 UTC  CROP  P21 P21_c01.jpg scan_box=706,1747,965,1821 size=700x200
2026-12-02 08:53:31 UTC  CROP  P23 P23_c01.jpg scan_box=1474,1757,1643,1825 size=700x282
2026-12-02 08:53:31 UTC  CROP  P24 P24_c01.jpg scan_box=843,1875,1257,1957 size=700x139
2026-12-02 08:53:31 UTC  CROP  P25 P25_c01.jpg scan_box=693,1981,994,2084 size=700x240
2026-12-02 08:53:32 UTC  CROP  P25 P25_c02.jpg scan_box=1041,1990,1361,2081 size=700x199
2026-12-02 08:53:32 UTC  CROP  P26 P26_c01.jpg scan_box=442,2063,694,2120 size=700x158
2026-12-02 08:53:32 UTC  CROP  P28 P28_c01.jpg scan_box=1128,2082,1343,2128 size=700x150
2026-12-02 08:53:32 UTC  CROP  X01 X01_c01.jpg scan_box=1480,2070,1635,2130 size=700x271 on=G05
2026-12-02 08:54:58 UTC  CROP  X01 X01_c02.jpg scan_box=1404,2031,1643,2131 size=700x293 on=G05
2026-12-02 08:55:49 UTC  READINGS  places=21 letters=42 seen_sha256=98da902c6e1e0aa28291734db5f897ed0a99b5a3c3d3e71250e3dd2cfc58087c
2026-12-02 08:58:53 UTC  APPLY  places=21 changed=6 page_sha256=d76524d2819c84feaee90cda0c538fcb9ce37ed2cc7158646191ef44e5e40729 answers_sha256=c1868e7727325d08c535504db7af30f78b2a3575a1b704ec8977a7ae1b1333e2 unknown_commands=0
2026-12-02 08:58:53 UTC  DONE  all conditions hold
2026-12-02 08:59:49 UTC  DONE  all conditions hold
```
