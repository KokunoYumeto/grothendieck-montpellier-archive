# How the run worked: Q156x9_11_156-9_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_11_156-9_053

Page: cote 156-9, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 12:51:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:47:36 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=24
2026-12-03 12:48:37 UTC  CROP  P02 P02_c01.jpg scan_box=270,322,477,448 size=700x426
2026-12-03 12:48:37 UTC  CROP  P03 P03_c01.jpg scan_box=1170,322,1300,426 size=700x560
2026-12-03 12:48:37 UTC  CROP  P04 P04_c01.jpg scan_box=259,454,933,791 size=700x350
2026-12-03 12:48:37 UTC  CROP  P05 P05_c01.jpg scan_box=382,806,525,888 size=700x401
2026-12-03 12:48:37 UTC  CROP  P07 P07_c01.jpg scan_box=1153,888,1305,960 size=700x332
2026-12-03 12:48:38 UTC  CROP  P08 P08_c01.jpg scan_box=550,987,913,1075 size=700x170
2026-12-03 12:48:38 UTC  CROP  P09 P09_c01.jpg scan_box=538,1050,1424,1162 size=700x88
2026-12-03 12:48:38 UTC  CROP  P10 P10_c01.jpg scan_box=273,1160,696,1235 size=700x124
2026-12-03 12:48:38 UTC  CROP  P11 P11_c01.jpg scan_box=1049,1145,1243,1224 size=700x285
2026-12-03 12:48:38 UTC  CROP  P12 P12_c01.jpg scan_box=641,1222,736,1302 size=700x589
2026-12-03 12:48:38 UTC  CROP  P13 P13_c01.jpg scan_box=456,1401,554,1480 size=700x564
2026-12-03 12:48:38 UTC  CROP  P14 P14_c01.jpg scan_box=283,1529,608,1647 size=700x254
2026-12-03 12:48:39 UTC  CROP  P15 P15_c01.jpg scan_box=1536,1502,1611,1580 size=673x700
2026-12-03 12:48:39 UTC  CROP  P16 P16_c01.jpg scan_box=763,1628,900,1698 size=700x358
2026-12-03 12:48:39 UTC  CROP  P18 P18_c01.jpg scan_box=1402,1632,1516,1690 size=700x356
2026-12-03 12:48:39 UTC  CROP  P19 P19_c01.jpg scan_box=681,1716,899,1805 size=700x286
2026-12-03 12:48:39 UTC  CROP  P20 P20_c01.jpg scan_box=1478,1725,1649,1798 size=700x299
2026-12-03 12:48:39 UTC  CROP  P21 P21_c01.jpg scan_box=1540,1927,1649,2008 size=700x520
2026-12-03 12:48:39 UTC  CROP  P22 P22_c01.jpg scan_box=928,2006,1158,2077 size=700x216
2026-12-03 12:48:40 UTC  CROP  P23 P23_c01.jpg scan_box=1158,2185,1272,2260 size=700x461
2026-12-03 12:48:40 UTC  CROP  P24 P24_c01.jpg scan_box=1041,2265,1183,2318 size=700x261
2026-12-03 12:49:26 UTC  READINGS  places=21 letters=39 seen_sha256=5a17ba9f699b5292affb7f51afaebd986e4cc7569a817353908c22919809c21f
2026-12-03 12:51:43 UTC  APPLY  places=21 changed=10 page_sha256=55a53b2939f7176be40ec32231c50d3e527971686a7e663a4a55779976d56dea answers_sha256=ff1ea837abb314d7bbceea08024ff910895ea76fdd6a45e5921f209702f44afb unknown_commands=0
2026-12-03 12:51:43 UTC  DONE  all conditions hold
```
