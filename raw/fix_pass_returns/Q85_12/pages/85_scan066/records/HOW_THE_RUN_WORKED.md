# How the run worked: Q85_12_85_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_12_85_066

Page: cote 85, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 10 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:22 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=40
2026-12-02 11:53:45 UTC  CROP  P02 P02_c01.jpg scan_box=831,55,892,125 size=610x700
2026-12-02 11:53:45 UTC  CROP  P03 P03_c01.jpg scan_box=480,179,680,246 size=700x234
2026-12-02 11:53:45 UTC  CROP  P04 P04_c01.jpg scan_box=377,312,488,380 size=700x429
2026-12-02 11:53:45 UTC  CROP  P05 P05_c01.jpg scan_box=670,381,1088,467 size=700x144
2026-12-02 11:53:46 UTC  CROP  P06 P06_c01.jpg scan_box=347,503,451,603 size=700x673 on=page.jpg
2026-12-02 11:53:46 UTC  CROP  P07 P07_c01.jpg scan_box=308,673,589,816 size=700x356
2026-12-02 11:53:46 UTC  CROP  P08 P08_c01.jpg scan_box=762,599,1279,698 size=700x134
2026-12-02 11:53:46 UTC  CROP  P10 P10_c01.jpg scan_box=955,675,1186,748 size=700x221
2026-12-02 11:53:46 UTC  CROP  P15 P15_c01.jpg scan_box=706,919,763,1019 size=399x700
2026-12-02 11:53:47 UTC  CROP  P16 P16_c01.jpg scan_box=1305,923,1425,989 size=700x385
2026-12-02 11:53:47 UTC  CROP  P18 P18_c01.jpg scan_box=568,968,1170,1063 size=700x110
2026-12-02 11:53:47 UTC  CROP  P19 P19_c01.jpg scan_box=1184,1003,1246,1106 size=421x700
2026-12-02 11:53:47 UTC  CROP  P20 P20_c01.jpg scan_box=1391,1011,1549,1080 size=700x306
2026-12-02 11:53:47 UTC  CROP  P23 P23_c01.jpg scan_box=870,1266,991,1333 size=700x388
2026-12-02 11:53:47 UTC  CROP  P24 P24_c01.jpg scan_box=722,1465,834,1564 size=700x619
2026-12-02 11:53:48 UTC  CROP  P25 P25_c01.jpg scan_box=713,1592,788,1656 size=700x597
2026-12-02 11:53:48 UTC  CROP  P26 P26_c01.jpg scan_box=864,1580,1024,1659 size=700x346
2026-12-02 11:53:48 UTC  CROP  P29 P29_c01.jpg scan_box=1385,1537,1663,1606 size=700x174
2026-12-02 11:53:48 UTC  CROP  P31 P31_c01.jpg scan_box=616,1669,885,1750 size=700x211
2026-12-02 11:53:48 UTC  CROP  P32 P32_c01.jpg scan_box=1070,1638,1344,1737 size=700x253
2026-12-02 11:53:49 UTC  CROP  P33 P33_c01.jpg scan_box=1202,1831,1319,1899 size=700x407
2026-12-02 11:53:49 UTC  CROP  P34 P34_c01.jpg scan_box=1016,1896,1077,1999 size=415x700
2026-12-02 11:53:49 UTC  CROP  P36 P36_c01.jpg scan_box=316,1972,739,2088 size=700x192
2026-12-02 11:53:49 UTC  CROP  P37 P37_c01.jpg scan_box=1085,1980,1250,2056 size=700x322
2026-12-02 11:53:49 UTC  CROP  P40 P40_c01.jpg scan_box=1351,2250,1541,2319 size=700x254
2026-12-02 11:56:15 UTC  READINGS  places=26 letters=52 seen_sha256=26b9a9fc3011c5e1702baefc26363acad4bea65318dd44e81da2a19ecff01816
2026-12-02 11:58:06 UTC  CROP  P18 P18_c02.jpg scan_box=892,969,1209,1028 size=700x130
2026-12-02 11:58:06 UTC  CROP  P30 P30_c01.jpg scan_box=298,1677,548,1748 size=700x199
2026-12-02 11:58:07 UTC  CROP  X01 X01_c01.jpg scan_box=943,1760,1164,1833 size=700x231 on=G07
2026-12-02 12:00:45 UTC  APPLY  places=26 changed=15 page_sha256=e8ab82189e47e7804edf4d7dc2c9cb7b73c645c1b9dd0364778891290d19273f answers_sha256=eb1b8be87642e6eed1f31028a1e4cb10bd1a488e1a3f6ee7d7ffc2afb54ce245 unknown_commands=0
2026-12-02 12:00:45 UTC  DONE  all conditions hold
2026-12-02 12:08:20 UTC  DONE  all conditions hold
```
