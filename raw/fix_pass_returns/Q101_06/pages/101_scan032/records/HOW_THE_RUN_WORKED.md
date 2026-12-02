# How the run worked: Q101_06_101_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_06_101_032

Page: cote 101, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:25 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=27
2026-12-02 09:06:26 UTC  CROP  P01 P01_c01.jpg scan_box=208,48,481,123 size=700x192
2026-12-02 09:06:26 UTC  CROP  P02 P02_c01.jpg scan_box=742,201,940,263 size=700x219
2026-12-02 09:06:26 UTC  CROP  P04 P04_c01.jpg scan_box=272,299,488,362 size=700x204
2026-12-02 09:06:26 UTC  CROP  P10 P10_c01.jpg scan_box=341,489,594,566 size=700x213
2026-12-02 09:06:27 UTC  CROP  P11 P11_c01.jpg scan_box=1239,459,1548,525 size=700x150
2026-12-02 09:06:27 UTC  CROP  P12 P12_c01.jpg scan_box=1079,550,1712,603 size=700x59
2026-12-02 09:06:27 UTC  CROP  P13 P13_c01.jpg scan_box=368,656,493,729 size=700x409
2026-12-02 09:06:27 UTC  CROP  P14 P14_c01.jpg scan_box=646,725,1096,808 size=700x129
2026-12-02 09:06:27 UTC  CROP  P15 P15_c01.jpg scan_box=642,808,1277,901 size=700x103
2026-12-02 09:06:27 UTC  CROP  P16 P16_c01.jpg scan_box=598,900,958,976 size=700x148
2026-12-02 09:06:27 UTC  CROP  P17 P17_c01.jpg scan_box=751,971,888,1054 size=700x424
2026-12-02 09:06:28 UTC  CROP  P18 P18_c01.jpg scan_box=1436,955,1698,1023 size=700x182
2026-12-02 09:06:28 UTC  CROP  P19 P19_c01.jpg scan_box=366,1068,641,1150 size=700x209
2026-12-02 09:06:28 UTC  CROP  P20 P20_c01.jpg scan_box=871,1126,1265,1190 size=700x114
2026-12-02 09:06:28 UTC  CROP  P21 P21_c01.jpg scan_box=1500,1235,1628,1299 size=700x350
2026-12-02 09:06:28 UTC  CROP  P22 P22_c01.jpg scan_box=1036,1317,1319,1400 size=700x205
2026-12-02 09:06:28 UTC  CROP  P23 P23_c01.jpg scan_box=788,1456,1697,1612 size=700x120
2026-12-02 09:06:29 UTC  CROP  P24 P24_c01.jpg scan_box=950,1674,1465,1730 size=700x76
2026-12-02 09:06:29 UTC  CROP  P27 P27_c01.jpg scan_box=1326,2038,1525,2124 size=700x303
2026-12-02 09:06:52 UTC  CROP  P28 P28_c01.jpg scan_box=27,720,358,1386 size=348x700
2026-12-02 09:06:52 UTC  CROP  P28 P28_c02.jpg scan_box=27,19,346,725 size=316x700
2026-12-02 09:06:52 UTC  CROP  P29 P29_c01.jpg scan_box=23,1445,323,2103 size=319x700
2026-12-02 09:06:52 UTC  CROP  P30 P30_c01.jpg scan_box=216,1417,323,2083 size=112x700
2026-12-02 09:07:35 UTC  CROP  P14 P14_c02.jpg scan_box=1236,715,1624,808 size=700x168
2026-12-02 09:07:35 UTC  CROP  P28 P28_c03.jpg scan_box=106,51,209,477 size=169x700
2026-12-02 09:07:35 UTC  CROP  P29 P29_c02.jpg scan_box=196,1567,315,1969 size=207x700
2026-12-02 09:07:35 UTC  CROP  P30 P30_c02.jpg scan_box=307,1425,402,2107 size=98x700
2026-12-02 09:07:35 UTC  CROP  P30 P30_c03.jpg scan_box=283,1138,402,1449 size=268x700
2026-12-02 09:09:40 UTC  READINGS  places=26 letters=51 seen_sha256=f89109332ad5244ad8ef7a825053d3b077b4ba86ac3db0e9e0c1efd0b48547e9
2026-12-02 09:11:53 UTC  CROP  P30 P30_c04.jpg scan_box=1078,1468,1445,1542 size=700x141 on=G04
2026-12-02 09:11:54 UTC  CROP  P08 P08_c01.jpg scan_box=1247,411,1319,469 size=700x564
2026-12-02 09:13:12 UTC  CROP  P20 P20_c02.jpg scan_box=1163,1129,1371,1179 size=700x168
2026-12-02 09:13:12 UTC  CROP  P29 P29_c03.jpg scan_box=224,1720,283,1882 size=255x700
2026-12-02 09:15:12 UTC  APPLY  places=26 changed=10 page_sha256=f5a87758edfc7603bee849e9d641a4257dd2af9ecf6dab1f4f33c8869278809e answers_sha256=0593658e05bd90189bcdfc70a2ab9dec5fad5e01a97adbd658d8df347f08b1d9 unknown_commands=0
2026-12-02 09:15:13 UTC  DONE  all conditions hold
2026-12-02 09:43:31 UTC  DONE  all conditions hold
```
