# How the run worked: Q85_03_85_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_03_85_016

Page: cote 85, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 08:52:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 2 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| low | 9 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 23 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:37 UTC  PLACES  places=34 pictures=8 his=0 placed_by_map=36
2026-12-02 08:20:46 UTC  CROP  P01 P01_c01.jpg scan_box=457,43,639,130 size=700x335
2026-12-02 08:20:46 UTC  CROP  P02 P02_c01.jpg scan_box=710,229,1051,304 size=700x154
2026-12-02 08:20:47 UTC  CROP  P03 P03_c01.jpg scan_box=1301,243,1411,307 size=700x407
2026-12-02 08:20:47 UTC  CROP  P05 P05_c01.jpg scan_box=1369,324,1497,377 size=700x290
2026-12-02 08:20:47 UTC  CROP  P06 P06_c01.jpg scan_box=844,346,1292,470 size=700x194
2026-12-02 08:20:47 UTC  CROP  P07 P07_c01.jpg scan_box=345,593,896,691 size=700x125
2026-12-02 08:20:47 UTC  CROP  P08 P08_c01.jpg scan_box=546,691,1035,811 size=700x172
2026-12-02 08:20:48 UTC  CROP  P09 P09_c01.jpg scan_box=1053,906,1258,977 size=700x242
2026-12-02 08:20:48 UTC  CROP  P10 P10_c01.jpg scan_box=1355,881,1527,981 size=700x407
2026-12-02 08:20:48 UTC  CROP  P12 P12_c01.jpg scan_box=810,1043,1194,1133 size=700x164
2026-12-02 08:20:48 UTC  CROP  P13 P13_c01.jpg scan_box=550,1132,794,1192 size=700x172
2026-12-02 08:20:49 UTC  CROP  P14 P14_c01.jpg scan_box=598,1184,659,1234 size=700x574
2026-12-02 08:20:49 UTC  CROP  P16 P16_c01.jpg scan_box=1006,1158,1656,1238 size=700x86
2026-12-02 08:20:49 UTC  CROP  P17 P17_c01.jpg scan_box=320,1212,389,1272 size=700x609
2026-12-02 08:20:49 UTC  CROP  P18 P18_c01.jpg scan_box=651,1229,999,1328 size=700x199
2026-12-02 08:20:49 UTC  CROP  P19 P19_c01.jpg scan_box=984,1227,1050,1276 size=700x520
2026-12-02 08:20:49 UTC  CROP  P20 P20_c01.jpg scan_box=630,1309,1035,1378 size=700x119
2026-12-02 08:20:49 UTC  CROP  P22 P22_c01.jpg scan_box=362,1470,688,1533 size=700x135
2026-12-02 08:20:50 UTC  CROP  P23 P23_c01.jpg scan_box=335,1524,393,1579 size=700x664
2026-12-02 08:20:50 UTC  CROP  P24 P24_c01.jpg scan_box=682,1522,762,1583 size=700x534
2026-12-02 08:20:50 UTC  CROP  P25 P25_c01.jpg scan_box=312,1614,458,1664 size=700x240
2026-12-02 08:20:50 UTC  CROP  P26 P26_c01.jpg scan_box=318,1663,413,1720 size=700x420
2026-12-02 08:20:50 UTC  CROP  P27 P27_c01.jpg scan_box=607,1648,925,1727 size=700x174
2026-12-02 08:20:50 UTC  CROP  P28 P28_c01.jpg scan_box=1412,1592,1626,1684 size=700x301
2026-12-02 08:20:50 UTC  CROP  P31 P31_c01.jpg scan_box=1129,1861,1223,1924 size=700x469
2026-12-02 08:20:51 UTC  CROP  P32 P32_c01.jpg scan_box=1449,1867,1526,1932 size=700x591
2026-12-02 08:20:51 UTC  CROP  P34 P34_c01.jpg scan_box=753,2008,1505,2085 size=700x72
2026-12-02 08:20:51 UTC  CROP  P35 P35_c01.jpg scan_box=412,2065,1096,2181 size=700x119
2026-12-02 08:20:51 UTC  CROP  P36 P36_c01.jpg scan_box=1090,2228,1628,2311 size=700x108
2026-12-02 08:20:51 UTC  CROP  P37 P37_c01.jpg scan_box=36,1964,289,2077 size=700x313 on=G07
2026-12-02 08:20:51 UTC  CROP  P38 P38_c01.jpg scan_box=40,399,264,711 size=503x700
2026-12-02 08:20:52 UTC  CROP  P39 P39_c01.jpg scan_box=39,1939,288,2085 size=700x410 on=G06
2026-12-02 08:22:43 UTC  READINGS  places=34 letters=67 seen_sha256=c3de945727e05c3bd9b18986459e06ced06c973bd06ce0647d4536e40573b3f8
2026-12-02 08:24:15 UTC  CROP  X01 X01_c01.jpg scan_box=465,146,650,206 size=700x227 on=G01
2026-12-02 08:24:16 UTC  CROP  X02 X02_c01.jpg scan_box=325,1468,696,1593 size=700x236 on=G05
2026-12-02 08:24:16 UTC  CROP  P05 P05_c02.jpg scan_box=1102,321,1488,390 size=700x125
2026-12-02 08:24:16 UTC  CROP  P06 P06_c02.jpg scan_box=855,346,1281,406 size=700x99
2026-12-02 08:24:16 UTC  CROP  P15 P15_c01.jpg scan_box=660,1167,976,1225 size=700x128 on=G04
2026-12-02 08:27:25 UTC  APPLY  places=34 changed=12 page_sha256=25cfd700e021cd1b654718aada4a2d998afa11299abf111b7d196a8dcde29f4f answers_sha256=f0c055f610322beb6d97f8eb332ee95df6f7495a0e12fc735e76af53973ff691 unknown_commands=0
2026-12-02 08:27:25 UTC  DONE  all conditions hold
2026-12-02 08:52:11 UTC  DONE  all conditions hold
```
