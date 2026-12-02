# How the run worked: Q64_06_64_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_06_64_154

Page: cote 64, scan 154. Written by tools/done.py from out/progress.log, 2026-12-02 09:29:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 19 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 21 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:37 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=33
2026-12-02 08:51:47 UTC  CROP  P01 P01_c01.jpg scan_box=247,12,750,319 size=700x427
2026-12-02 08:51:47 UTC  CROP  P01 P01_c02.jpg scan_box=222,341,555,527 size=700x391
2026-12-02 08:51:48 UTC  CROP  P01 P01_c03.jpg scan_box=715,676,1445,854 size=700x171
2026-12-02 08:51:48 UTC  CROP  P01 P01_c04.jpg scan_box=1292,492,1665,583 size=700x171
2026-12-02 08:51:48 UTC  CROP  P02 P02_c01.jpg scan_box=826,1083,1127,1175 size=700x214
2026-12-02 08:51:48 UTC  CROP  P03 P03_c01.jpg scan_box=1258,1176,1521,1257 size=700x216
2026-12-02 08:51:48 UTC  CROP  P04 P04_c01.jpg scan_box=940,1242,1424,1328 size=700x124
2026-12-02 08:51:48 UTC  CROP  P05 P05_c01.jpg scan_box=203,1336,319,1412 size=700x459
2026-12-02 08:51:49 UTC  CROP  P06 P06_c01.jpg scan_box=334,1326,689,1405 size=700x156
2026-12-02 08:51:49 UTC  CROP  P08 P08_c01.jpg scan_box=1238,1321,1420,1393 size=700x277
2026-12-02 08:51:49 UTC  CROP  P09 P09_c01.jpg scan_box=1396,1320,1642,1385 size=700x185
2026-12-02 08:51:49 UTC  CROP  P10 P10_c01.jpg scan_box=609,1389,727,1460 size=700x421
2026-12-02 08:51:49 UTC  CROP  P11 P11_c01.jpg scan_box=1053,1385,1204,1453 size=700x315
2026-12-02 08:51:49 UTC  CROP  P12 P12_c01.jpg scan_box=1252,1378,1444,1456 size=700x284
2026-12-02 08:51:49 UTC  CROP  P16 P16_c01.jpg scan_box=1285,1501,1382,1567 size=700x476
2026-12-02 08:51:50 UTC  CROP  P17 P17_c01.jpg scan_box=238,1596,390,1662 size=700x304
2026-12-02 08:51:50 UTC  CROP  P19 P19_c01.jpg scan_box=728,1703,854,1775 size=700x400
2026-12-02 08:52:21 UTC  CROP  P01 P01_c05.jpg scan_box=470,858,811,952 size=700x193
2026-12-02 08:52:21 UTC  CROP  P20 P20_c01.jpg scan_box=231,1775,342,1867 size=700x580
2026-12-02 08:52:22 UTC  CROP  P21 P21_c01.jpg scan_box=1154,1760,1656,1861 size=700x141
2026-12-02 08:52:22 UTC  CROP  P21 P21_c02.jpg scan_box=1160,1820,1587,1878 size=700x95
2026-12-02 08:52:22 UTC  CROP  P23 P23_c01.jpg scan_box=1194,1899,1655,1989 size=700x137
2026-12-02 08:52:22 UTC  CROP  P24 P24_c01.jpg scan_box=562,2039,733,2074 size=700x143 on=G05
2026-12-02 08:52:22 UTC  CROP  P25 P25_c01.jpg scan_box=733,2026,1004,2079 size=700x137 on=G05
2026-12-02 08:52:22 UTC  CROP  P26 P26_c01.jpg scan_box=1465,2000,1542,2058 size=700x527
2026-12-02 08:52:22 UTC  CROP  P27 P27_c01.jpg scan_box=243,2096,361,2152 size=700x332
2026-12-02 08:52:23 UTC  CROP  P28 P28_c01.jpg scan_box=846,2072,1105,2130 size=700x157
2026-12-02 08:52:23 UTC  CROP  P29 P29_c01.jpg scan_box=1265,2066,1385,2133 size=700x391
2026-12-02 08:52:23 UTC  CROP  P30 P30_c01.jpg scan_box=994,2130,1109,2220 size=700x548
2026-12-02 08:52:23 UTC  CROP  P31 P31_c01.jpg scan_box=1111,2206,1236,2269 size=700x353
2026-12-02 08:52:23 UTC  CROP  P32 P32_c01.jpg scan_box=242,2275,575,2346 size=700x149
2026-12-02 08:52:23 UTC  CROP  P33 P33_c01.jpg scan_box=1276,2260,1426,2327 size=700x313
2026-12-02 08:52:57 UTC  CROP  P24 P24_c02.jpg scan_box=546,2017,650,2081 size=700x431 on=G05
2026-12-02 08:54:04 UTC  READINGS  places=28 letters=56 seen_sha256=ce9b5dd1505ef2ebd1a88ea6b0795900073d377baa06fa255c758404a747b6ff
2026-12-02 08:58:23 UTC  APPLY  places=28 changed=6 page_sha256=0f607a1e68bd15f678a44671579258095575a084fbad799225e0d7dc4c89a8fd answers_sha256=aed985fd291675a127cc7062cca8ba4fe01daead3f8f9f009308032798dc4610 unknown_commands=0
2026-12-02 08:58:23 UTC  DONE  all conditions hold
2026-12-02 09:29:43 UTC  DONE  all conditions hold
```
