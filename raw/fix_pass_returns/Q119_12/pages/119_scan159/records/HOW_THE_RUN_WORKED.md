# How the run worked: Q119_12_119_159

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_12_119_159

Page: cote 119, scan 159. Written by tools/done.py from out/progress.log, 2026-12-02 20:04:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 11 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:56:32 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=31
2026-12-02 19:58:25 UTC  CROP  P01 P01_c01.jpg scan_box=512,66,830,156 size=700x198
2026-12-02 19:58:25 UTC  CROP  P02 P02_c01.jpg scan_box=885,169,1330,270 size=700x159
2026-12-02 19:58:26 UTC  CROP  P03 P03_c01.jpg scan_box=311,273,596,343 size=700x172
2026-12-02 19:58:26 UTC  CROP  P04 P04_c01.jpg scan_box=328,335,422,416 size=700x603
2026-12-02 19:58:27 UTC  CROP  P05 P05_c01.jpg scan_box=773,336,972,419 size=700x292
2026-12-02 19:58:27 UTC  CROP  P06 P06_c01.jpg scan_box=881,592,1110,709 size=700x358
2026-12-02 19:58:28 UTC  CROP  P07 P07_c01.jpg scan_box=435,721,1006,860 size=700x170
2026-12-02 19:58:28 UTC  CROP  P07 P07_c02.jpg scan_box=1065,739,1503,816 size=700x123
2026-12-02 19:58:29 UTC  CROP  P08 P08_c01.jpg scan_box=1064,799,1371,912 size=700x258
2026-12-02 19:58:29 UTC  CROP  P09 P09_c01.jpg scan_box=1368,910,1503,984 size=700x384
2026-12-02 19:58:29 UTC  CROP  P10 P10_c01.jpg scan_box=1196,975,1618,1079 size=700x173
2026-12-02 19:58:30 UTC  CROP  P13 P13_c01.jpg scan_box=1305,1145,1657,1248 size=700x205
2026-12-02 19:58:31 UTC  CROP  P14 P14_c01.jpg scan_box=514,1236,1019,1336 size=700x139
2026-12-02 19:58:31 UTC  CROP  P15 P15_c01.jpg scan_box=1529,1214,1662,1326 size=700x589
2026-12-02 19:58:31 UTC  CROP  P16 P16_c01.jpg scan_box=683,1406,824,1487 size=700x402
2026-12-02 19:58:32 UTC  CROP  P18 P18_c01.jpg scan_box=481,1477,821,1593 size=700x239
2026-12-02 19:58:32 UTC  CROP  P19 P19_c01.jpg scan_box=810,1457,1122,1573 size=700x260
2026-12-02 19:58:33 UTC  CROP  P20 P20_c01.jpg scan_box=1119,1452,1619,1545 size=700x130
2026-12-02 19:58:33 UTC  CROP  P21 P21_c01.jpg scan_box=528,1566,819,1645 size=700x190
2026-12-02 19:58:34 UTC  CROP  P24 P24_c01.jpg scan_box=1343,1633,1657,1725 size=700x205
2026-12-02 19:58:34 UTC  CROP  P26 P26_c01.jpg scan_box=1305,1754,1590,1845 size=700x224
2026-12-02 19:58:34 UTC  CROP  P29 P29_c01.jpg scan_box=1348,1914,1523,1999 size=700x340
2026-12-02 19:58:35 UTC  CROP  P30 P30_c01.jpg scan_box=1356,2002,1591,2086 size=700x250
2026-12-02 19:58:35 UTC  CROP  P31 P31_c01.jpg scan_box=1057,2067,1365,2145 size=700x177
2026-12-02 19:58:36 UTC  CROP  P32 P32_c01.jpg scan_box=13,475,443,862 size=700x630 on=G02
2026-12-02 19:58:36 UTC  CROP  P33 P33_c01.jpg scan_box=6,1401,264,1757 size=507x700 on=M01
2026-12-02 19:58:37 UTC  CROP  P34 P34_c01.jpg scan_box=2,1715,268,2150 size=428x700 on=M01
2026-12-02 20:00:09 UTC  READINGS  places=27 letters=52 seen_sha256=0b8b5bac9165db10a1b9b99fc62a95b421996d4bdcc3cf116836ae6216c19f32
2026-12-02 20:01:51 UTC  CROP  P08 P08_c02.jpg scan_box=185,873,363,973 size=700x393
2026-12-02 20:01:52 UTC  CROP  X01 X01_c01.jpg scan_box=371,1855,580,1941 size=700x288 on=G04
2026-12-02 20:04:32 UTC  APPLY  places=27 changed=18 page_sha256=a44a8ad7cee330562e02e16bb3397b3c11943a0d45a2a6eceb6da0342aca6778 answers_sha256=92a4e5d97ede91b0f23bb4a295b8533d2d425edb7f6fb4e1f81424273ad43d93 unknown_commands=0
2026-12-02 20:04:32 UTC  DONE  all conditions hold
```
