# How the run worked: Q4_07_4_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q4_07_4_005

Page: cote 4, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 13 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:02:25 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=27
2026-12-02 12:03:55 UTC  CROP  P01 P01_c01.jpg scan_box=673,356,956,404 size=700x119
2026-12-02 12:03:55 UTC  CROP  P02 P02_c01.jpg scan_box=1049,358,1330,405 size=700x117
2026-12-02 12:03:56 UTC  CROP  P03 P03_c01.jpg scan_box=1389,349,1538,407 size=700x272
2026-12-02 12:03:56 UTC  CROP  P04 P04_c01.jpg scan_box=238,429,374,490 size=700x314
2026-12-02 12:03:56 UTC  CROP  P06 P06_c01.jpg scan_box=1544,656,1675,705 size=700x262
2026-12-02 12:03:57 UTC  CROP  P07 P07_c01.jpg scan_box=759,701,1006,777 size=700x215
2026-12-02 12:03:57 UTC  CROP  P08 P08_c01.jpg scan_box=1510,871,1672,920 size=700x212
2026-12-02 12:03:57 UTC  CROP  P09 P09_c01.jpg scan_box=381,950,464,1011 size=700x514
2026-12-02 12:03:58 UTC  CROP  P10 P10_c01.jpg scan_box=1240,943,1315,1004 size=700x569
2026-12-02 12:03:58 UTC  CROP  P11 P11_c01.jpg scan_box=242,1017,310,1080 size=700x649
2026-12-02 12:03:58 UTC  CROP  P12 P12_c01.jpg scan_box=348,984,752,1064 size=700x139
2026-12-02 12:03:59 UTC  CROP  P13 P13_c01.jpg scan_box=999,1024,1229,1071 size=700x143
2026-12-02 12:03:59 UTC  CROP  P14 P14_c01.jpg scan_box=1196,1087,1404,1148 size=700x205
2026-12-02 12:04:00 UTC  CROP  P15 P15_c01.jpg scan_box=1049,1161,1135,1224 size=700x513
2026-12-02 12:04:00 UTC  CROP  P16 P16_c01.jpg scan_box=542,1299,706,1353 size=700x230
2026-12-02 12:04:01 UTC  CROP  P17 P17_c01.jpg scan_box=955,1320,1202,1399 size=700x224
2026-12-02 12:04:01 UTC  CROP  P17 P17_c02.jpg scan_box=718,1474,1101,1550 size=700x139
2026-12-02 12:04:01 UTC  CROP  P18 P18_c01.jpg scan_box=226,1512,332,1566 size=700x357
2026-12-02 12:04:01 UTC  CROP  P19 P19_c01.jpg scan_box=484,1606,650,1672 size=700x278
2026-12-02 12:04:02 UTC  CROP  P20 P20_c01.jpg scan_box=1624,1617,1674,1676 size=593x700
2026-12-02 12:04:02 UTC  CROP  P22 P22_c01.jpg scan_box=706,1767,801,1816 size=700x361
2026-12-02 12:04:02 UTC  CROP  P23 P23_c01.jpg scan_box=384,1841,468,1890 size=700x408
2026-12-02 12:04:02 UTC  CROP  P25 P25_c01.jpg scan_box=1486,1840,1673,1891 size=700x191
2026-12-02 12:04:03 UTC  CROP  P27 P27_c01.jpg scan_box=1475,1909,1673,1954 size=700x159
2026-12-02 12:04:03 UTC  CROP  P28 P28_c01.jpg scan_box=1205,1330,1665,1473 size=700x218 on=G04
2026-12-02 12:05:42 UTC  CROP  X01 X01_c01.jpg scan_box=434,1897,507,1972 size=681x700 on=G05
2026-12-02 12:06:55 UTC  READINGS  places=24 letters=46 seen_sha256=8f239bd0fec967bb77bae427a38eef922e96ad21f75d4e8b1dbea57b2ac6cf00
2026-12-02 12:08:24 UTC  CROP  X02 X02_c01.jpg scan_box=1197,1087,1401,1151 size=700x220 on=G03
2026-12-02 12:10:02 UTC  APPLY  places=24 changed=17 page_sha256=652679dd8fb6941bedf4250845fcf55b7e76e3e523bce3af1938bf72378e9aeb answers_sha256=0c1ef0c1993868fb83e036f527f0b42f5c6f9b2f15a03e5b6d071aa46b5b8867 unknown_commands=0
2026-12-02 12:10:02 UTC  DONE  all conditions hold
2026-12-02 12:18:15 UTC  DONE  all conditions hold
```
