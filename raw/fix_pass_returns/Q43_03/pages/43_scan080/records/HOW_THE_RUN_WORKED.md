# How the run worked: Q43_03_43_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_03_43_080

Page: cote 43, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 12 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:32 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=18
2026-12-02 09:23:32 UTC  CROP  P01 P01_c01.jpg scan_box=893,40,1252,185 size=700x283
2026-12-02 09:23:33 UTC  CROP  P01 P01_c02.jpg scan_box=951,155,1254,293 size=700x319
2026-12-02 09:23:33 UTC  CROP  P02 P02_c01.jpg scan_box=512,353,1255,431 size=700x73
2026-12-02 09:23:33 UTC  CROP  P03 P03_c01.jpg scan_box=207,450,559,563 size=700x225
2026-12-02 09:23:33 UTC  CROP  P04 P04_c01.jpg scan_box=685,461,1333,541 size=700x86
2026-12-02 09:23:33 UTC  CROP  P05 P05_c01.jpg scan_box=620,542,933,609 size=700x150
2026-12-02 09:23:33 UTC  CROP  P06 P06_c01.jpg scan_box=1129,540,1632,616 size=700x106
2026-12-02 09:23:34 UTC  CROP  P07 P07_c01.jpg scan_box=640,615,1112,727 size=700x166
2026-12-02 09:23:34 UTC  CROP  P08 P08_c01.jpg scan_box=1368,677,1482,731 size=700x332
2026-12-02 09:23:34 UTC  CROP  P09 P09_c01.jpg scan_box=1481,674,1656,757 size=700x332
2026-12-02 09:23:34 UTC  CROP  P10 P10_c01.jpg scan_box=224,736,558,870 size=700x281
2026-12-02 09:23:34 UTC  CROP  P11 P11_c01.jpg scan_box=382,978,780,1055 size=700x135
2026-12-02 09:23:34 UTC  CROP  P12 P12_c01.jpg scan_box=379,1072,542,1199 size=700x545
2026-12-02 09:23:34 UTC  CROP  P12 P12_c02.jpg scan_box=931,1087,1225,1199 size=700x267
2026-12-02 09:23:34 UTC  CROP  P13 P13_c01.jpg scan_box=497,1247,860,1315 size=700x131
2026-12-02 09:23:35 UTC  CROP  P14 P14_c01.jpg scan_box=856,1231,1510,1308 size=700x82
2026-12-02 09:23:35 UTC  CROP  P15 P15_c01.jpg scan_box=1043,1393,1271,1486 size=700x286
2026-12-02 09:23:35 UTC  CROP  P15 P15_c02.jpg scan_box=1419,1393,1658,1517 size=700x363
2026-12-02 09:23:35 UTC  CROP  P16 P16_c01.jpg scan_box=708,1703,1261,1775 size=700x91
2026-12-02 09:23:35 UTC  CROP  P17 P17_c01.jpg scan_box=1040,1792,1532,1864 size=700x102
2026-12-02 09:23:35 UTC  CROP  P18 P18_c01.jpg scan_box=626,1953,1032,2079 size=700x217
2026-12-02 09:23:36 UTC  CROP  P19 P19_c01.jpg scan_box=17,13,303,307 size=681x700 on=G01
2026-12-02 09:23:36 UTC  CROP  P20 P20_c01.jpg scan_box=288,198,534,383 size=700x526 on=G01
2026-12-02 09:23:36 UTC  CROP  P21 P21_c01.jpg scan_box=1393,14,1664,185 size=700x442 on=G01
2026-12-02 09:23:36 UTC  CROP  P22 P22_c01.jpg scan_box=920,240,1658,361 size=700x115 on=G01
2026-12-02 09:23:36 UTC  CROP  P23 P23_c01.jpg scan_box=1226,1513,1524,1719 size=700x484 on=G04
2026-12-02 09:31:08 UTC  READINGS  places=23 letters=38 seen_sha256=cafccbf0c573525351d7b59d14e8b0f0243997769652c34bcc0c098892213a80
2026-12-02 09:32:44 UTC  CROP  P02 P02_c02.jpg scan_box=1312,318,1590,430 size=700x282
2026-12-02 09:32:45 UTC  CROP  P07 P07_c02.jpg scan_box=638,659,880,720 size=700x176
2026-12-02 09:36:32 UTC  APPLY  places=23 changed=22 page_sha256=a2795b6a997da28019be3e2f92fab4e7f9e3bc6a25fb2f52e6783e382078342d answers_sha256=c0d971a19fa79a42448e31632762e8c1e7d8c9fb2a4e6a81533af7b845dab089 unknown_commands=1
2026-12-02 09:36:32 UTC  DONE  all conditions hold
2026-12-02 09:49:34 UTC  DONE  all conditions hold
```
