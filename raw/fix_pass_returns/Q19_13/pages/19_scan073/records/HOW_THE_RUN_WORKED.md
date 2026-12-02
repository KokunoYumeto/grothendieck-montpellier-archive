# How the run worked: Q19_13_19_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_13_19_073

Page: cote 19, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:45:22 UTC  PLACES  places=29 pictures=4 his=0 placed_by_map=33
2026-12-02 08:46:23 UTC  CROP  P01 P01_c01.jpg scan_box=1364,153,1584,227 size=700x235
2026-12-02 08:46:23 UTC  CROP  P02 P02_c01.jpg scan_box=315,281,384,344 size=700x639
2026-12-02 08:46:23 UTC  CROP  P03 P03_c01.jpg scan_box=315,330,550,381 size=700x152
2026-12-02 08:46:23 UTC  CROP  P04 P04_c01.jpg scan_box=949,343,1620,411 size=700x71
2026-12-02 08:46:23 UTC  CROP  P04 P04_c02.jpg scan_box=483,406,781,460 size=700x127
2026-12-02 08:46:24 UTC  CROP  P05 P05_c01.jpg scan_box=1345,394,1492,460 size=700x314
2026-12-02 08:46:24 UTC  CROP  P06 P06_c01.jpg scan_box=1302,431,1487,493 size=700x235
2026-12-02 08:46:24 UTC  CROP  P07 P07_c01.jpg scan_box=286,449,569,537 size=700x218
2026-12-02 08:46:24 UTC  CROP  P07 P07_c02.jpg scan_box=573,442,827,527 size=700x234
2026-12-02 08:46:24 UTC  CROP  P08 P08_c01.jpg scan_box=206,504,1074,598 size=700x76
2026-12-02 08:46:24 UTC  CROP  P09 P09_c01.jpg scan_box=524,550,1173,625 size=700x81
2026-12-02 08:46:25 UTC  CROP  P10 P10_c01.jpg scan_box=805,601,1595,665 size=700x57
2026-12-02 08:46:25 UTC  CROP  P11 P11_c01.jpg scan_box=381,719,659,808 size=700x224
2026-12-02 08:46:25 UTC  CROP  P13 P13_c01.jpg scan_box=754,807,1253,891 size=700x118
2026-12-02 08:46:25 UTC  CROP  P14 P14_c01.jpg scan_box=1257,775,1618,880 size=700x204
2026-12-02 08:46:25 UTC  CROP  P15 P15_c01.jpg scan_box=664,903,858,973 size=700x253
2026-12-02 08:46:25 UTC  CROP  P16 P16_c01.jpg scan_box=1173,879,1373,946 size=700x234
2026-12-02 08:46:26 UTC  CROP  P18 P18_c01.jpg scan_box=1222,987,1308,1051 size=700x521
2026-12-02 08:46:26 UTC  CROP  P19 P19_c01.jpg scan_box=1325,975,1394,1060 size=568x700
2026-12-02 08:46:26 UTC  CROP  P20 P20_c01.jpg scan_box=245,1060,1001,1169 size=700x101
2026-12-02 08:46:26 UTC  CROP  P22 P22_c01.jpg scan_box=279,1307,504,1373 size=700x205
2026-12-02 08:46:26 UTC  CROP  P23 P23_c01.jpg scan_box=813,1274,962,1340 size=700x310
2026-12-02 08:46:27 UTC  CROP  P24 P24_c01.jpg scan_box=1142,1250,1225,1315 size=700x548
2026-12-02 08:46:27 UTC  CROP  P25 P25_c01.jpg scan_box=287,1601,564,1707 size=700x268
2026-12-02 08:46:27 UTC  CROP  P27 P27_c01.jpg scan_box=1040,1758,1236,1839 size=700x289
2026-12-02 08:46:27 UTC  CROP  P28 P28_c01.jpg scan_box=1197,1679,1543,1767 size=700x178
2026-12-02 08:46:27 UTC  CROP  P29 P29_c01.jpg scan_box=1045,1850,1464,1967 size=700x195
2026-12-02 08:46:27 UTC  CROP  P30 P30_c01.jpg scan_box=261,1981,442,2062 size=700x313
2026-12-02 08:46:28 UTC  CROP  P31 P31_c01.jpg scan_box=248,2031,952,2123 size=700x91
2026-12-02 08:46:28 UTC  CROP  P32 P32_c01.jpg scan_box=704,2008,1071,2108 size=700x191
2026-12-02 08:46:28 UTC  CROP  P33 P33_c01.jpg scan_box=1357,1993,1628,2070 size=700x199
2026-12-02 08:47:42 UTC  READINGS  places=29 letters=57 seen_sha256=ece582f9fca3db91da57629d145e30acdc9b0b87813cfedb897d9a072fae0437
2026-12-02 08:49:02 UTC  CROP  P07 P07_c03.jpg scan_box=595,440,666,519 size=629x700
2026-12-02 08:49:02 UTC  CROP  P10 P10_c02.jpg scan_box=924,584,1111,652 size=700x255
2026-12-02 08:49:02 UTC  CROP  P30 P30_c02.jpg scan_box=246,1012,387,1082 size=700x348 on=G02
2026-12-02 08:49:02 UTC  CROP  P32 P32_c02.jpg scan_box=908,2007,1050,2067 size=700x296
2026-12-02 08:51:22 UTC  APPLY  places=29 changed=13 page_sha256=e6b39594571b168545e1e8144aea21bd653b44a1c382898f5ef7d5b4ebb4f2cf answers_sha256=b7b9901f7f61cb2d93b7fd09d88a0ae604e3c2c5cf7e412a6cb81424cdb8c300 unknown_commands=0
2026-12-02 08:51:22 UTC  DONE  all conditions hold
2026-12-02 09:07:13 UTC  DONE  all conditions hold
```
