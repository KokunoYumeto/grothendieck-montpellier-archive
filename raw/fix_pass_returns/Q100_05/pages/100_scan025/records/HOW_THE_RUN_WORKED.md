# How the run worked: Q100_05_100_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_05_100_025

Page: cote 100, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:36:03 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=29
2026-12-02 19:38:01 UTC  CROP  P01 P01_c01.jpg scan_box=672,58,1187,119 size=700x83
2026-12-02 19:38:02 UTC  CROP  P02 P02_c01.jpg scan_box=630,136,680,183 size=700x658
2026-12-02 19:38:03 UTC  CROP  P03 P03_c01.jpg scan_box=822,131,1041,190 size=700x189
2026-12-02 19:38:04 UTC  CROP  P04 P04_c01.jpg scan_box=1439,128,1636,206 size=700x277
2026-12-02 19:38:06 UTC  CROP  P05 P05_c01.jpg scan_box=450,204,621,270 size=700x270
2026-12-02 19:38:07 UTC  CROP  P06 P06_c01.jpg scan_box=1282,158,1467,238 size=700x303
2026-12-02 19:38:07 UTC  CROP  P07 P07_c01.jpg scan_box=57,436,236,637 size=623x700
2026-12-02 19:38:09 UTC  CROP  P08 P08_c01.jpg scan_box=909,423,1258,496 size=700x146
2026-12-02 19:38:09 UTC  CROP  P09 P09_c01.jpg scan_box=986,628,1159,726 size=700x397
2026-12-02 19:38:10 UTC  CROP  P10 P10_c01.jpg scan_box=1168,628,1324,685 size=700x256
2026-12-02 19:38:11 UTC  CROP  P11 P11_c01.jpg scan_box=1492,719,1648,799 size=700x359 on=G04
2026-12-02 19:38:12 UTC  CROP  P12 P12_c01.jpg scan_box=298,783,528,843 size=700x183
2026-12-02 19:38:12 UTC  CROP  P13 P13_c01.jpg scan_box=701,796,870,849 size=700x220
2026-12-02 19:38:13 UTC  CROP  P14 P14_c01.jpg scan_box=1352,761,1578,826 size=700x201
2026-12-02 19:38:13 UTC  CROP  P17 P17_c01.jpg scan_box=871,809,1151,862 size=700x132
2026-12-02 19:38:14 UTC  CROP  P19 P19_c01.jpg scan_box=263,896,467,961 size=700x223
2026-12-02 19:38:14 UTC  CROP  P20 P20_c01.jpg scan_box=683,851,881,941 size=700x318
2026-12-02 19:38:15 UTC  CROP  P21 P21_c01.jpg scan_box=264,969,522,1035 size=700x179
2026-12-02 19:38:15 UTC  CROP  P22 P22_c01.jpg scan_box=773,1179,1008,1262 size=700x247
2026-12-02 19:38:16 UTC  CROP  P24 P24_c01.jpg scan_box=1390,1318,1606,1413 size=700x308
2026-12-02 19:38:17 UTC  CROP  P25 P25_c01.jpg scan_box=1160,1490,1301,1563 size=700x362
2026-12-02 19:38:18 UTC  CROP  P26 P26_c01.jpg scan_box=678,1696,773,1758 size=700x457
2026-12-02 19:38:18 UTC  CROP  P28 P28_c01.jpg scan_box=1415,1686,1716,1777 size=700x212
2026-12-02 19:38:19 UTC  CROP  P29 P29_c01.jpg scan_box=301,1819,394,1888 size=700x519
2026-12-02 19:39:14 UTC  CROP  P13 P13_c02.jpg scan_box=1199,780,1322,831 size=700x290
2026-12-02 19:39:14 UTC  CROP  P17 P17_c02.jpg scan_box=871,809,943,846 size=700x360
2026-12-02 19:39:14 UTC  CROP  P12 P12_c02.jpg scan_box=1553,734,1669,799 size=700x392
2026-12-02 19:39:51 UTC  READINGS  places=25 letters=49 seen_sha256=70e57bf2be6121221292c38488ad4d017643920ff23939a44b307ae28f0aa449
2026-12-02 19:40:13 UTC  CROP  P08 P08_c02.jpg scan_box=819,506,1490,699 size=700x201
2026-12-02 19:41:40 UTC  CROP  X01 X01_c01.jpg scan_box=870,810,944,850 size=700x378 on=G04
2026-12-02 19:41:40 UTC  CROP  X02 X02_c01.jpg scan_box=1243,806,1614,898 size=700x174 on=G04
2026-12-02 19:43:39 UTC  APPLY  places=25 changed=10 page_sha256=31dd1851d19f5cf2666fde104f1e13e529601ad73461363e0831f2224fe73d1a answers_sha256=c02a08991620f14aa7baeaa2d63ccaae3ca175b5670ea6f15c8d16cf65ffd874 unknown_commands=0
2026-12-02 19:43:39 UTC  DONE  all conditions hold
```
