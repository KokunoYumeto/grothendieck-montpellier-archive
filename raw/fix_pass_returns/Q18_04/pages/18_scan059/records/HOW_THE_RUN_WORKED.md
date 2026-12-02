# How the run worked: Q18_04_18_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_04_18_059

Page: cote 18, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:22 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=23
2026-12-02 12:39:14 UTC  CROP  P01 P01_c01.jpg scan_box=522,128,611,215 size=700x684
2026-12-02 12:39:15 UTC  CROP  P02 P02_c01.jpg scan_box=626,105,1290,215 size=700x116
2026-12-02 12:39:16 UTC  CROP  P03 P03_c01.jpg scan_box=586,239,772,350 size=700x418
2026-12-02 12:39:16 UTC  CROP  P05 P05_c01.jpg scan_box=622,447,917,545 size=700x233
2026-12-02 12:39:17 UTC  CROP  P09 P09_c01.jpg scan_box=304,841,500,947 size=700x379
2026-12-02 12:39:18 UTC  CROP  P09 P09_c02.jpg scan_box=456,825,1158,938 size=700x113
2026-12-02 12:39:19 UTC  CROP  P10 P10_c01.jpg scan_box=350,925,627,992 size=700x169
2026-12-02 12:39:20 UTC  CROP  P11 P11_c01.jpg scan_box=1279,870,1435,983 size=700x507
2026-12-02 12:39:21 UTC  CROP  P13 P13_c01.jpg scan_box=759,1366,994,1455 size=700x265
2026-12-02 12:39:22 UTC  CROP  P14 P14_c01.jpg scan_box=967,1418,1146,1533 size=700x450
2026-12-02 12:39:23 UTC  CROP  P15 P15_c01.jpg scan_box=1321,1371,1632,1499 size=700x288
2026-12-02 12:39:24 UTC  CROP  P16 P16_c01.jpg scan_box=294,1682,419,1783 size=700x566
2026-12-02 12:39:25 UTC  CROP  P17 P17_c01.jpg scan_box=765,1607,1116,1738 size=700x261
2026-12-02 12:39:26 UTC  CROP  P18 P18_c01.jpg scan_box=1102,1598,1628,1727 size=700x172
2026-12-02 12:39:26 UTC  CROP  P19 P19_c01.jpg scan_box=1191,1725,1360,1837 size=700x464
2026-12-02 12:39:27 UTC  CROP  P20 P20_c01.jpg scan_box=371,1944,828,2042 size=700x150
2026-12-02 12:39:29 UTC  CROP  P20 P20_c02.jpg scan_box=828,1921,1350,2043 size=700x164
2026-12-02 12:39:29 UTC  CROP  P21 P21_c01.jpg scan_box=1392,1942,1521,2011 size=700x374
2026-12-02 12:39:31 UTC  CROP  P23 P23_c01.jpg scan_box=1417,2029,1628,2119 size=700x299
2026-12-02 12:39:32 UTC  CROP  P24 P24_c01.jpg scan_box=34,1347,300,1579 size=700x611 on=page.jpg
2026-12-02 12:39:33 UTC  CROP  P25 P25_c01.jpg scan_box=52,1810,311,1956 size=700x395 on=G05
2026-12-02 12:40:42 UTC  CROP  P06 P06_c01.jpg scan_box=953,569,1259,661 size=700x210
2026-12-02 12:40:42 UTC  CROP  P22 P22_c01.jpg scan_box=793,2031,978,2101 size=700x265
2026-12-02 12:41:27 UTC  READINGS  places=21 letters=42 seen_sha256=ce379ff7f209d642d8d2793d241f9ce0d3796f79c988ea04a7a887d800e648fb
2026-12-02 12:43:40 UTC  CROP  P18 P18_c02.jpg scan_box=299,1802,406,1872 size=700x458
2026-12-02 12:44:10 UTC  CROP  X01 X01_c01.jpg scan_box=1296,1794,1612,1894 size=700x222 on=G05
2026-12-02 12:46:12 UTC  APPLY  places=21 changed=9 page_sha256=fd2b9232266dca7f45c71df87bcbaf94802d8aea28ece8cf513eef88a3996279 answers_sha256=53fb7ddbb6cc4f4a8d4b971d90f403002774c49c61fed4421e83e9303c69c619 unknown_commands=1
2026-12-02 12:46:12 UTC  DONE  all conditions hold
2026-12-02 12:48:19 UTC  DONE  all conditions hold
```
