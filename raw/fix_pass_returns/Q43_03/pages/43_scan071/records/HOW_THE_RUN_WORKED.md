# How the run worked: Q43_03_43_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_03_43_071

Page: cote 43, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 10 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:07 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=28
2026-12-02 09:06:38 UTC  CROP  P01 P01_c01.jpg scan_box=326,73,1071,173 size=700x94
2026-12-02 09:06:38 UTC  CROP  P02 P02_c01.jpg scan_box=1108,104,1462,186 size=700x162
2026-12-02 09:06:39 UTC  CROP  P03 P03_c01.jpg scan_box=286,224,751,316 size=700x138
2026-12-02 09:06:39 UTC  CROP  P05 P05_c01.jpg scan_box=860,337,1118,426 size=700x241
2026-12-02 09:06:39 UTC  CROP  P06 P06_c01.jpg scan_box=1250,374,1361,420 size=700x290
2026-12-02 09:06:39 UTC  CROP  P08 P08_c01.jpg scan_box=1451,432,1650,500 size=700x239
2026-12-02 09:06:39 UTC  CROP  P09 P09_c01.jpg scan_box=412,503,889,548 size=700x66
2026-12-02 09:06:40 UTC  CROP  P10 P10_c01.jpg scan_box=1092,506,1569,553 size=700x69
2026-12-02 09:06:40 UTC  CROP  P11 P11_c01.jpg scan_box=811,531,1053,578 size=700x136
2026-12-02 09:06:40 UTC  CROP  P12 P12_c01.jpg scan_box=536,591,600,654 size=700x689
2026-12-02 09:06:40 UTC  CROP  P13 P13_c01.jpg scan_box=1300,582,1654,670 size=700x174
2026-12-02 09:06:40 UTC  CROP  P14 P14_c01.jpg scan_box=630,750,710,875 size=448x700
2026-12-02 09:06:40 UTC  CROP  P15 P15_c01.jpg scan_box=1402,820,1663,879 size=700x158
2026-12-02 09:06:40 UTC  CROP  P16 P16_c01.jpg scan_box=419,960,626,1023 size=700x213
2026-12-02 09:06:41 UTC  CROP  P16 P16_c02.jpg scan_box=864,959,1122,1042 size=700x225
2026-12-02 09:06:41 UTC  CROP  P16 P16_c03.jpg scan_box=1302,955,1432,1038 size=700x447
2026-12-02 09:06:41 UTC  CROP  P17 P17_c01.jpg scan_box=1078,1086,1246,1187 size=700x421
2026-12-02 09:06:41 UTC  CROP  P17 P17_c02.jpg scan_box=1502,1132,1665,1211 size=700x339
2026-12-02 09:06:41 UTC  CROP  P18 P18_c01.jpg scan_box=1358,1191,1632,1258 size=700x171
2026-12-02 09:06:42 UTC  CROP  P19 P19_c01.jpg scan_box=424,1272,508,1361 size=661x700
2026-12-02 09:06:42 UTC  CROP  P21 P21_c01.jpg scan_box=1126,1429,1274,1470 size=700x194
2026-12-02 09:06:42 UTC  CROP  P22 P22_c01.jpg scan_box=662,1490,941,1570 size=700x201
2026-12-02 09:06:42 UTC  CROP  P23 P23_c01.jpg scan_box=436,1597,534,1682 size=700x607
2026-12-02 09:06:42 UTC  CROP  P26 P26_c01.jpg scan_box=1134,1735,1282,1788 size=700x251
2026-12-02 09:06:42 UTC  CROP  P27 P27_c01.jpg scan_box=685,1816,851,1866 size=700x211
2026-12-02 09:06:43 UTC  CROP  P28 P28_c01.jpg scan_box=424,1898,691,1981 size=700x218
2026-12-02 09:06:43 UTC  CROP  P28 P28_c02.jpg scan_box=945,1964,1596,2115 size=700x162
2026-12-02 09:06:43 UTC  CROP  P29 P29_c01.jpg scan_box=1092,28,1479,215 size=700x338 on=G01
2026-12-02 09:06:43 UTC  CROP  P30 P30_c01.jpg scan_box=1310,1512,1664,1670 size=700x312 on=G05
2026-12-02 09:06:43 UTC  CROP  P31 P31_c01.jpg scan_box=37,1686,430,2096 size=671x700 on=G06
2026-12-02 09:06:43 UTC  CROP  P32 P32_c01.jpg scan_box=1374,1822,1665,1934 size=700x269 on=G06
2026-12-02 09:08:26 UTC  READINGS  places=28 letters=48 seen_sha256=205737d2243c8adb5ee88801bbd3c81267c06b68fd99f4f07ea1a1f994b97fec
2026-12-02 09:13:57 UTC  APPLY-STOPPED  row P14: decided_by is ''; write one of STROKE, HIS, PAGE, INK, SKELETON, SENSE, PLAIN (PAGE with its band, e.g. PAGE B03).
2026-12-02 09:14:21 UTC  APPLY  places=28 changed=15 page_sha256=04b12e63d6f44383efc5a2b4beab87390958e32fa73225064d55507fdd96c049 answers_sha256=7f939c4aede5c76a95b004e55bb967c7443301b8041b3c39c81ee4776a9ad8c5 unknown_commands=1
2026-12-02 09:14:21 UTC  DONE  all conditions hold
2026-12-02 09:49:34 UTC  DONE  all conditions hold
```
