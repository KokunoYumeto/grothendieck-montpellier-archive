# How the run worked: Q131_04_131_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_04_131_031

Page: cote 131, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 09:37:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 13 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:11 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=27
2026-12-02 09:04:53 UTC  CROP  P01 P01_c01.jpg scan_box=925,146,1004,210 size=700x567
2026-12-02 09:04:53 UTC  CROP  P02 P02_c01.jpg scan_box=1222,147,1316,223 size=700x566
2026-12-02 09:04:53 UTC  CROP  P03 P03_c01.jpg scan_box=1363,131,1673,228 size=700x219
2026-12-02 09:04:53 UTC  CROP  P04 P04_c01.jpg scan_box=332,520,470,618 size=700x497
2026-12-02 09:04:54 UTC  CROP  P07 P07_c01.jpg scan_box=688,889,990,966 size=700x178
2026-12-02 09:04:54 UTC  CROP  P08 P08_c01.jpg scan_box=1071,877,1340,971 size=700x245
2026-12-02 09:04:54 UTC  CROP  P09 P09_c01.jpg scan_box=441,1096,523,1159 size=700x538
2026-12-02 09:04:54 UTC  CROP  P12 P12_c01.jpg scan_box=1443,1003,1556,1121 size=670x700
2026-12-02 09:04:54 UTC  CROP  P13 P13_c01.jpg scan_box=443,1245,530,1329 size=700x676
2026-12-02 09:04:54 UTC  CROP  P14 P14_c01.jpg scan_box=1386,1227,1458,1299 size=700x700
2026-12-02 09:04:55 UTC  CROP  P15 P15_c01.jpg scan_box=1403,1465,1643,1549 size=700x245
2026-12-02 09:04:55 UTC  CROP  P16 P16_c01.jpg scan_box=474,1642,567,1723 size=700x610
2026-12-02 09:04:55 UTC  CROP  P17 P17_c01.jpg scan_box=1195,1632,1277,1707 size=700x640
2026-12-02 09:04:55 UTC  CROP  P18 P18_c01.jpg scan_box=1285,1632,1364,1707 size=700x665
2026-12-02 09:04:55 UTC  CROP  P19 P19_c01.jpg scan_box=1363,1621,1558,1699 size=700x280
2026-12-02 09:04:56 UTC  CROP  P20 P20_c01.jpg scan_box=1263,1688,1362,1757 size=700x488
2026-12-02 09:04:56 UTC  CROP  P21 P21_c01.jpg scan_box=403,1778,507,1867 size=700x599
2026-12-02 09:04:56 UTC  CROP  P21 P21_c02.jpg scan_box=582,1781,883,1874 size=700x216
2026-12-02 09:04:56 UTC  CROP  P21 P21_c03.jpg scan_box=1091,1764,1329,1867 size=700x303
2026-12-02 09:04:56 UTC  CROP  P22 P22_c01.jpg scan_box=999,1861,1186,1938 size=700x288
2026-12-02 09:04:56 UTC  CROP  P27 P27_c01.jpg scan_box=506,2031,592,2116 size=700x692
2026-12-02 09:04:57 UTC  CROP  P28 P28_c01.jpg scan_box=1283,1528,1676,1655 size=700x226
2026-12-02 09:04:57 UTC  CROP  P29 P29_c01.jpg scan_box=26,1422,511,1822 size=700x577
2026-12-02 09:04:57 UTC  CROP  P29 P29_c02.jpg scan_box=34,1738,522,2127 size=700x558
2026-12-02 09:07:02 UTC  READINGS  places=21 letters=39 seen_sha256=63809541b2f39c80171d6784b7ebe4d0513d40b28a7604b9460c17ca3841ff4d
2026-12-02 09:08:23 UTC  CROP  P28 P28_c02.jpg scan_box=1482,1582,1676,1632 size=700x180
2026-12-02 09:10:34 UTC  APPLY  places=21 changed=9 page_sha256=d9032db1bdcc35affd3d221d260415912ec0954ab5fe5c5f40ca34814b01a913 answers_sha256=c1b14b08443db72cb59a6fe8a8600a1ef058af3e9f2b9436d098baaf6a566f5f unknown_commands=0
2026-12-02 09:10:34 UTC  DONE  all conditions hold
2026-12-02 09:37:05 UTC  DONE  all conditions hold
```
