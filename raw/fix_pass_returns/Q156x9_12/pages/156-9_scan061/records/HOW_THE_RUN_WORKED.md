# How the run worked: Q156x9_12_156-9_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_12_156-9_061

Page: cote 156-9, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 14:51:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 11 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:37:05 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=21
2026-12-03 14:39:49 UTC  CROP  P01 P01_c01.jpg scan_box=591,238,706,336 size=700x597
2026-12-03 14:39:50 UTC  CROP  P02 P02_c01.jpg scan_box=960,242,1484,322 size=700x107
2026-12-03 14:39:50 UTC  CROP  P03 P03_c01.jpg scan_box=794,330,892,420 size=700x643
2026-12-03 14:39:50 UTC  CROP  P04 P04_c01.jpg scan_box=680,819,843,901 size=700x352
2026-12-03 14:39:50 UTC  CROP  P05 P05_c01.jpg scan_box=647,1050,758,1155 size=700x662
2026-12-03 14:39:50 UTC  CROP  P06 P06_c01.jpg scan_box=1013,1036,1260,1166 size=700x368
2026-12-03 14:39:50 UTC  CROP  P07 P07_c01.jpg scan_box=534,1147,641,1245 size=700x641
2026-12-03 14:39:50 UTC  CROP  P08 P08_c01.jpg scan_box=857,1103,1128,1241 size=700x356
2026-12-03 14:39:51 UTC  CROP  P09 P09_c01.jpg scan_box=628,1231,1127,1349 size=700x166 on=G03
2026-12-03 14:39:51 UTC  CROP  P10 P10_c01.jpg scan_box=1180,1235,1598,1349 size=700x191 on=G03
2026-12-03 14:39:51 UTC  CROP  P11 P11_c01.jpg scan_box=252,1352,793,1459 size=700x138
2026-12-03 14:39:51 UTC  CROP  P12 P12_c01.jpg scan_box=547,1482,792,1587 size=700x300
2026-12-03 14:39:51 UTC  CROP  P12 P12_c02.jpg scan_box=953,1460,1444,1593 size=700x190
2026-12-03 14:39:51 UTC  CROP  P13 P13_c01.jpg scan_box=227,1573,392,1745 size=672x700 on=page.jpg
2026-12-03 14:39:51 UTC  CROP  P14 P14_c01.jpg scan_box=497,1616,864,1738 size=700x233
2026-12-03 14:39:52 UTC  CROP  P15 P15_c01.jpg scan_box=847,1605,1178,1732 size=700x269
2026-12-03 14:39:52 UTC  CROP  P16 P16_c01.jpg scan_box=522,1827,971,1935 size=700x168
2026-12-03 14:39:52 UTC  CROP  P17 P17_c01.jpg scan_box=1068,1818,1659,1974 size=700x185 on=G03
2026-12-03 14:39:52 UTC  CROP  P18 P18_c01.jpg scan_box=256,2005,639,2109 size=700x190
2026-12-03 14:39:52 UTC  CROP  P19 P19_c01.jpg scan_box=314,2091,789,2194 size=700x152
2026-12-03 14:39:52 UTC  CROP  P19 P19_c02.jpg scan_box=773,2069,1159,2167 size=700x178
2026-12-03 14:39:53 UTC  CROP  P19 P19_c03.jpg scan_box=1159,2063,1480,2161 size=700x214
2026-12-03 14:39:53 UTC  CROP  P20 P20_c01.jpg scan_box=909,2185,1296,2265 size=700x145
2026-12-03 14:39:53 UTC  CROP  P22 P22_c01.jpg scan_box=11,1461,512,1877 size=700x581 on=page.jpg
2026-12-03 14:39:53 UTC  CROP  P22 P22_c02.jpg scan_box=343,1289,859,1709 size=700x570 on=page.jpg
2026-12-03 14:39:53 UTC  CROP  P23 P23_c01.jpg scan_box=47,2102,321,2335 size=700x595 on=G04
2026-12-03 14:42:27 UTC  CROP  P14 P14_c02.jpg scan_box=680,1643,786,1728 size=700x561
2026-12-03 14:42:27 UTC  CROP  P19 P19_c04.jpg scan_box=1336,2078,1428,2156 size=700x593
2026-12-03 14:44:35 UTC  READINGS  places=22 letters=40 seen_sha256=9b81f283b43126bf7e0023bc26e983b04c50e0a602fbc62d65f40322e421cb9c
2026-12-03 14:48:40 UTC  CROP  X01 X01_c01.jpg scan_box=271,330,360,421 size=685x700 on=G01
2026-12-03 14:48:40 UTC  CROP  X02 X02_c01.jpg scan_box=514,324,722,414 size=700x303 on=G01
2026-12-03 14:48:41 UTC  CROP  X03 X03_c01.jpg scan_box=1410,1232,1548,1353 size=700x614 on=G03
2026-12-03 14:50:50 UTC  APPLY  places=22 changed=23 page_sha256=08bdf41dc1da230cbc26595d54e22398aea7993a963c978687148659300671b0 answers_sha256=b706084dfc6bcca6a50b7f5d7fa79b36ab8d56e81425869f335a44da572bb0c6 unknown_commands=0
2026-12-03 14:50:51 UTC  DONE  all conditions hold
2026-12-03 14:51:21 UTC  DONE  all conditions hold
```
