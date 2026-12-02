# How the run worked: Q19_03_19_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_03_19_015

Page: cote 19, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 16 |
| low | 7 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 18 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:59 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=35
2026-12-02 08:32:10 UTC  CROP  P01 P01_c01.jpg scan_box=865,19,1278,117 size=700x166
2026-12-02 08:32:10 UTC  CROP  P02 P02_c01.jpg scan_box=972,111,1331,181 size=700x136
2026-12-02 08:32:11 UTC  CROP  P05 P05_c01.jpg scan_box=240,414,332,491 size=700x586
2026-12-02 08:32:11 UTC  CROP  P06 P06_c01.jpg scan_box=820,421,922,502 size=700x556
2026-12-02 08:32:11 UTC  CROP  P07 P07_c01.jpg scan_box=1163,490,1351,562 size=700x268
2026-12-02 08:32:11 UTC  CROP  P08 P08_c01.jpg scan_box=765,570,903,635 size=700x330
2026-12-02 08:32:11 UTC  CROP  P09 P09_c01.jpg scan_box=591,744,733,809 size=700x320
2026-12-02 08:32:12 UTC  CROP  P10 P10_c01.jpg scan_box=1067,750,1350,825 size=700x186
2026-12-02 08:32:12 UTC  CROP  P11 P11_c01.jpg scan_box=1385,750,1547,824 size=700x320
2026-12-02 08:32:12 UTC  CROP  P14 P14_c01.jpg scan_box=723,945,892,1001 size=700x232
2026-12-02 08:32:12 UTC  CROP  P15 P15_c01.jpg scan_box=1095,945,1294,1007 size=700x218
2026-12-02 08:32:12 UTC  CROP  P16 P16_c01.jpg scan_box=455,1022,619,1102 size=700x341
2026-12-02 08:32:12 UTC  CROP  P17 P17_c01.jpg scan_box=1122,1040,1675,1114 size=700x94
2026-12-02 08:32:12 UTC  CROP  P19 P19_c01.jpg scan_box=1520,1064,1740,1186 size=700x388
2026-12-02 08:32:13 UTC  CROP  P21 P21_c01.jpg scan_box=739,1189,973,1272 size=700x248
2026-12-02 08:32:13 UTC  CROP  P23 P23_c01.jpg scan_box=921,1297,1018,1348 size=700x368
2026-12-02 08:32:13 UTC  CROP  P25 P25_c01.jpg scan_box=1487,1364,1660,1456 size=700x372
2026-12-02 08:32:13 UTC  CROP  P26 P26_c01.jpg scan_box=1640,1386,1729,1457 size=700x558
2026-12-02 08:32:13 UTC  CROP  P27 P27_c01.jpg scan_box=1132,1551,1338,1632 size=700x275
2026-12-02 08:32:14 UTC  CROP  P28 P28_c01.jpg scan_box=417,1728,542,1789 size=700x342
2026-12-02 08:32:14 UTC  CROP  P30 P30_c01.jpg scan_box=1354,1717,1581,1796 size=700x244
2026-12-02 08:32:14 UTC  CROP  P32 P32_c01.jpg scan_box=784,1904,1231,1979 size=700x117
2026-12-02 08:32:14 UTC  CROP  P34 P34_c01.jpg scan_box=1068,2066,1231,2148 size=700x352
2026-12-02 08:32:14 UTC  CROP  P35 P35_c01.jpg scan_box=1236,2072,1420,2165 size=700x354
2026-12-02 08:33:08 UTC  READINGS  places=26 letters=50 seen_sha256=00f5e89c6ac1d7af3470be8f313d83b64699596e3bcdf1b8511590078ca1a8d9
2026-12-02 08:34:07 UTC  CROP  P15 P15_c02.jpg scan_box=1379,952,1468,1029 size=700x606
2026-12-02 08:34:07 UTC  CROP  P05 P05_c02.jpg scan_box=908,410,1458,496 size=700x109
2026-12-02 08:34:07 UTC  CROP  P01 P01_c02.jpg scan_box=1268,21,1537,101 size=700x208
2026-12-02 08:35:34 UTC  APPLY  places=26 changed=6 page_sha256=9b77a2906bbac0793b06e5f530574fb52362bb8a8108dfaf56a4bf7c468f43cd answers_sha256=76b251205d1cc3228e5ec72f0529a38a0958ae5e50afebffab79976192c88268 unknown_commands=0
2026-12-02 08:35:34 UTC  DONE  all conditions hold
2026-12-02 09:03:56 UTC  DONE  all conditions hold
```
