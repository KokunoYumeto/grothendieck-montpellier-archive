# How the run worked: Q93_06_93_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_06_93_167

Page: cote 93, scan 167. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:29:52 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=26
2026-12-02 11:30:26 UTC  CROP  P02 P02_c01.jpg scan_box=731,255,971,337 size=700x239
2026-12-02 11:30:26 UTC  CROP  P03 P03_c01.jpg scan_box=415,493,1298,588 size=700x75
2026-12-02 11:30:26 UTC  CROP  P04 P04_c01.jpg scan_box=1327,494,1488,552 size=700x252
2026-12-02 11:30:26 UTC  CROP  P05 P05_c01.jpg scan_box=662,580,982,649 size=700x151
2026-12-02 11:30:26 UTC  CROP  P06 P06_c01.jpg scan_box=1153,559,1364,655 size=700x318
2026-12-02 11:30:27 UTC  CROP  P07 P07_c01.jpg scan_box=1409,549,1529,618 size=700x402
2026-12-02 11:30:27 UTC  CROP  P08 P08_c01.jpg scan_box=415,666,670,782 size=700x318
2026-12-02 11:30:27 UTC  CROP  P08 P08_c02.jpg scan_box=876,659,1151,741 size=700x209
2026-12-02 11:30:27 UTC  CROP  P09 P09_c01.jpg scan_box=298,824,412,877 size=700x325
2026-12-02 11:30:27 UTC  CROP  P10 P10_c01.jpg scan_box=1571,772,1677,873 size=700x667
2026-12-02 11:30:28 UTC  CROP  P11 P11_c01.jpg scan_box=433,1007,903,1108 size=700x150
2026-12-02 11:30:28 UTC  CROP  P11 P11_c02.jpg scan_box=962,953,1537,1079 size=700x153
2026-12-02 11:30:28 UTC  CROP  P12 P12_c01.jpg scan_box=620,1093,991,1194 size=700x191
2026-12-02 11:30:28 UTC  CROP  P13 P13_c01.jpg scan_box=1285,1054,1566,1153 size=700x247
2026-12-02 11:30:28 UTC  CROP  P14 P14_c01.jpg scan_box=1544,1050,1633,1123 size=700x574
2026-12-02 11:30:29 UTC  CROP  P16 P16_c01.jpg scan_box=419,1209,541,1305 size=700x551
2026-12-02 11:30:29 UTC  CROP  P17 P17_c01.jpg scan_box=549,1199,825,1294 size=700x241
2026-12-02 11:30:29 UTC  CROP  P18 P18_c01.jpg scan_box=424,1319,678,1386 size=700x185
2026-12-02 11:30:29 UTC  CROP  P19 P19_c01.jpg scan_box=290,1409,646,1507 size=700x193
2026-12-02 11:30:29 UTC  CROP  P20 P20_c01.jpg scan_box=503,1463,623,1520 size=700x332
2026-12-02 11:30:30 UTC  CROP  P22 P22_c01.jpg scan_box=450,1505,600,1594 size=700x415
2026-12-02 11:30:30 UTC  CROP  P22 P22_c02.jpg scan_box=839,1461,1247,1565 size=700x178
2026-12-02 11:30:30 UTC  CROP  P23 P23_c01.jpg scan_box=754,1734,1019,1826 size=700x243
2026-12-02 11:30:30 UTC  CROP  P24 P24_c01.jpg scan_box=1283,1761,1580,1848 size=700x205
2026-12-02 11:30:30 UTC  CROP  P25 P25_c01.jpg scan_box=311,1994,540,2070 size=700x232
2026-12-02 11:30:31 UTC  CROP  P26 P26_c01.jpg scan_box=452,2054,820,2125 size=700x135
2026-12-02 11:31:24 UTC  READINGS  places=23 letters=46 seen_sha256=283db239e143de7c14352ce66f07f2331b257618bed41d04ebbcaab78147a1f9
2026-12-02 11:32:02 UTC  CROP  P10 P10_c02.jpg scan_box=301,982,421,1061 size=700x461 on=G03
2026-12-02 11:32:03 UTC  CROP  P11 P11_c03.jpg scan_box=1209,959,1330,1055 size=700x555
2026-12-02 11:33:08 UTC  CROP  X01 X01_c01.jpg scan_box=724,407,1349,498 size=700x102 on=G02
2026-12-02 11:34:18 UTC  APPLY  places=23 changed=6 page_sha256=f8553cdbd03c00d53ba93c324c6f3b1f60f99cb6f69a6f79e7e6525da95280b5 answers_sha256=49ed9a7eb84a3637413e0aed5894bb780c202b68bd417979b1a77b9a95ada787 unknown_commands=0
2026-12-02 11:34:18 UTC  DONE  all conditions hold
2026-12-02 12:19:41 UTC  DONE  all conditions hold
2026-12-02 12:20:49 UTC  DONE  all conditions hold
```
