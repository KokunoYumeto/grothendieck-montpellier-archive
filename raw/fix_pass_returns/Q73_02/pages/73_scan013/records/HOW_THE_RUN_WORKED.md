# How the run worked: Q73_02_73_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_02_73_013

Page: cote 73, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:05:33 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=12
2026-12-02 13:07:22 UTC  CROP  P02 P02_c01.jpg scan_box=38,142,97,193 size=700x605
2026-12-02 13:07:22 UTC  CROP  P03 P03_c01.jpg scan_box=61,189,125,226 size=700x405
2026-12-02 13:07:22 UTC  CROP  P04 P04_c01.jpg scan_box=125,190,175,237 size=700x658
2026-12-02 13:07:22 UTC  CROP  P05 P05_c01.jpg scan_box=187,214,230,254 size=700x651
2026-12-02 13:07:23 UTC  CROP  P06 P06_c01.jpg scan_box=224,185,294,241 size=700x560
2026-12-02 13:07:23 UTC  CROP  P07 P07_c01.jpg scan_box=283,157,342,195 size=700x451
2026-12-02 13:07:23 UTC  CROP  P08 P08_c01.jpg scan_box=315,95,391,142 size=700x433
2026-12-02 13:07:23 UTC  CROP  P09 P09_c01.jpg scan_box=298,58,368,96 size=700x380
2026-12-02 13:07:24 UTC  CROP  P10 P10_c01.jpg scan_box=271,21,346,62 size=700x383
2026-12-02 13:07:24 UTC  CROP  P11 P11_c01.jpg scan_box=8,265,520,402 size=700x187
2026-12-02 13:07:24 UTC  CROP  P11 P11_c02.jpg scan_box=18,400,508,536 size=700x194
2026-12-02 13:07:24 UTC  CROP  P12 P12_c01.jpg scan_box=1034,197,1612,405 size=700x252
2026-12-02 13:07:25 UTC  CROP  P13 P13_c01.jpg scan_box=132,551,512,713 size=700x298
2026-12-02 13:07:25 UTC  CROP  P14 P14_c01.jpg scan_box=1042,719,1353,894 size=700x394
2026-12-02 13:07:25 UTC  CROP  P15 P15_c01.jpg scan_box=142,778,757,860 size=700x93
2026-12-02 13:07:25 UTC  CROP  P16 P16_c01.jpg scan_box=157,852,828,1046 size=700x202
2026-12-02 13:07:26 UTC  CROP  P17 P17_c01.jpg scan_box=141,1072,645,1213 size=700x196
2026-12-02 13:07:26 UTC  CROP  P17 P17_c02.jpg scan_box=131,1267,595,1366 size=700x149
2026-12-02 13:07:26 UTC  CROP  P18 P18_c01.jpg scan_box=132,1419,339,1490 size=700x240
2026-12-02 13:07:26 UTC  CROP  P19 P19_c01.jpg scan_box=331,1414,722,1507 size=700x166
2026-12-02 13:07:27 UTC  CROP  P20 P20_c01.jpg scan_box=945,1413,1121,1490 size=700x306
2026-12-02 13:07:27 UTC  CROP  P21 P21_c01.jpg scan_box=1354,1387,1500,1480 size=700x446
2026-12-02 13:07:27 UTC  CROP  P21 P21_c02.jpg scan_box=360,1497,967,1567 size=700x81
2026-12-02 13:07:27 UTC  CROP  P22 P22_c01.jpg scan_box=565,1682,904,1784 size=700x211
2026-12-02 13:07:27 UTC  CROP  P23 P23_c01.jpg scan_box=133,1504,322,1737 size=568x700 on=G05
2026-12-02 13:09:46 UTC  READINGS  places=23 letters=46 seen_sha256=4dea87549d6808407c67b72dcdff57a6d2d644d91a9340fa7e8111d06d7ee20b
2026-12-02 13:10:26 UTC  CROP  P13 P13_c02.jpg scan_box=969,564,1051,646 size=700x700
2026-12-02 13:10:26 UTC  CROP  P16 P16_c02.jpg scan_box=283,947,366,1008 size=700x514
2026-12-02 13:10:26 UTC  CROP  P22 P22_c02.jpg scan_box=220,1680,290,1743 size=700x630
2026-12-02 13:13:58 UTC  APPLY  places=23 changed=7 page_sha256=38b390a01a50fde95a15a7f6adeb37681346bfe343f0cd525733d66e31aa0883 answers_sha256=7036e23be48fc146d4a3c67b16ee21cfdf9789256148778368ed2194a5ebbee7 unknown_commands=0
2026-12-02 13:13:58 UTC  DONE  all conditions hold
2026-12-02 13:27:10 UTC  DONE  all conditions hold
```
