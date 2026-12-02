# How the run worked: Q134x2_17_134-2_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_17_134-2_007

Page: cote 134-2, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:09:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 10 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:55:58 UTC  PLACES  places=23 pictures=7 his=2 placed_by_map=31
2026-12-02 08:57:29 UTC  CROP  P01 P01_c01.jpg scan_box=490,133,571,183 size=700x432
2026-12-02 08:57:29 UTC  CROP  P03 P03_c01.jpg scan_box=560,224,651,295 size=700x546
2026-12-02 08:57:29 UTC  CROP  P04 P04_c01.jpg scan_box=531,614,1224,691 size=700x78
2026-12-02 08:57:29 UTC  CROP  P05 P05_c01.jpg scan_box=272,672,341,747 size=644x700
2026-12-02 08:57:29 UTC  CROP  P06 P06_c01.jpg scan_box=330,678,771,739 size=700x97
2026-12-02 08:57:30 UTC  CROP  P08 P08_c01.jpg scan_box=842,781,1058,849 size=700x220
2026-12-02 08:57:30 UTC  CROP  P10 P10_c01.jpg scan_box=1073,920,1600,998 size=700x104
2026-12-02 08:57:30 UTC  CROP  P11 P11_c01.jpg scan_box=1470,980,1676,1030 size=700x170
2026-12-02 08:57:30 UTC  CROP  P13 P13_c01.jpg scan_box=287,1069,359,1152 size=607x700
2026-12-02 08:57:30 UTC  CROP  P15 P15_c01.jpg scan_box=978,1088,1055,1158 size=700x636
2026-12-02 08:57:30 UTC  CROP  P16 P16_c01.jpg scan_box=551,1143,626,1201 size=700x541
2026-12-02 08:57:31 UTC  CROP  P17 P17_c01.jpg scan_box=1183,1261,1668,1331 size=700x101
2026-12-02 08:57:31 UTC  CROP  P18 P18_c01.jpg scan_box=1103,1309,1568,1347 size=700x57
2026-12-02 08:57:31 UTC  CROP  P19 P19_c01.jpg scan_box=319,1305,774,1353 size=700x74
2026-12-02 08:57:31 UTC  CROP  P21 P21_c01.jpg scan_box=654,1441,749,1499 size=700x427
2026-12-02 08:58:27 UTC  CROP  P12 P12_c01.jpg scan_box=459,1036,739,1079 size=700x108 on=G05
2026-12-02 08:58:27 UTC  CROP  P23 P23_c01.jpg scan_box=1530,1554,1658,1614 size=700x328
2026-12-02 08:58:27 UTC  CROP  P24 P24_c01.jpg scan_box=1360,1656,1440,1725 size=700x604
2026-12-02 08:58:27 UTC  CROP  P25 P25_c01.jpg scan_box=531,1730,609,1785 size=700x494
2026-12-02 08:58:27 UTC  CROP  P26 P26_c01.jpg scan_box=1045,1725,1131,1782 size=700x464
2026-12-02 08:58:28 UTC  CROP  P28 P28_c01.jpg scan_box=840,1905,939,1959 size=700x382
2026-12-02 08:58:28 UTC  CROP  P29 P29_c01.jpg scan_box=911,1908,1011,1956 size=700x336
2026-12-02 08:58:28 UTC  CROP  P30 P30_c01.jpg scan_box=1521,1956,1667,2012 size=700x268
2026-12-02 08:58:28 UTC  CROP  P31 P31_c01.jpg scan_box=1004,2019,1070,2072 size=700x562
2026-12-02 08:59:44 UTC  READINGS  places=23 letters=45 seen_sha256=8ad0774b2836b3b90d493b2f1ec152bc27589fbb64b50140f9083d12f32744f4
2026-12-02 09:03:22 UTC  CROP  X01 X01_c01.jpg scan_box=209,843,309,927 size=700x588 on=G04
2026-12-02 09:03:23 UTC  CROP  X02 X02_c01.jpg scan_box=115,1240,343,1858 size=258x700 on=page.jpg
2026-12-02 09:03:23 UTC  CROP  X03 X03_c01.jpg scan_box=212,1720,305,1840 size=542x700 on=G06
2026-12-02 09:03:23 UTC  CROP  X04 X04_c01.jpg scan_box=435,788,596,859 size=700x309 on=G03
2026-12-02 09:06:06 UTC  APPLY  places=23 changed=16 page_sha256=ff539845ad5430dfc40486f896daea8bfc3e642ec44a29dcebc4adbb3ac9c287 answers_sha256=b5461a100226214e85bdd098403e4cd674ab4fded387c0f50934c6967b573b68 unknown_commands=0
2026-12-02 09:06:06 UTC  DONE  all conditions hold
2026-12-02 09:08:10 UTC  APPLY  places=23 changed=18 page_sha256=2ea6efc2a15d37fc185ea684129e18d0867086a08ad8d67b49d6e1ceeebadfc9 answers_sha256=4c53458db5163565b589bf3d60d2a32550a16adbebb8d4192888a89873874329 unknown_commands=0
2026-12-02 09:08:10 UTC  DONE  all conditions hold
2026-12-02 09:09:34 UTC  DONE  all conditions hold
```
