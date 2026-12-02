# How the run worked: Q161x3_05_161-3_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_05_161-3_029

Page: cote 161-3, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 13 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:25:24 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=24
2026-12-02 08:27:11 UTC  CROP  P01 P01_c01.jpg scan_box=452,15,512,65 size=700x583
2026-12-02 08:27:11 UTC  CROP  P02 P02_c01.jpg scan_box=805,15,907,79 size=700x439
2026-12-02 08:27:12 UTC  CROP  P03 P03_c01.jpg scan_box=529,107,1133,192 size=700x99
2026-12-02 08:27:12 UTC  CROP  P03 P03_c02.jpg scan_box=1140,93,1694,241 size=700x187
2026-12-02 08:27:12 UTC  CROP  P03 P03_c03.jpg scan_box=720,196,1309,293 size=700x115
2026-12-02 08:27:12 UTC  CROP  P04 P04_c01.jpg scan_box=514,276,735,342 size=700x209
2026-12-02 08:27:12 UTC  CROP  P05 P05_c01.jpg scan_box=1450,251,1707,398 size=700x400
2026-12-02 08:27:12 UTC  CROP  P06 P06_c01.jpg scan_box=550,365,919,505 size=700x266
2026-12-02 08:27:12 UTC  CROP  P07 P07_c01.jpg scan_box=933,341,1253,436 size=700x208
2026-12-02 08:27:13 UTC  CROP  P07 P07_c02.jpg scan_box=1005,518,1503,642 size=700x174
2026-12-02 08:27:13 UTC  CROP  P08 P08_c01.jpg scan_box=321,603,949,730 size=700x142
2026-12-02 08:27:13 UTC  CROP  P09 P09_c01.jpg scan_box=1199,749,1690,885 size=700x194
2026-12-02 08:27:13 UTC  CROP  P10 P10_c01.jpg scan_box=1211,904,1711,1130 size=700x316
2026-12-02 08:27:56 UTC  CROP  P11 P11_c01.jpg scan_box=58,1054,553,1290 size=700x334
2026-12-02 08:27:57 UTC  CROP  P12 P12_c01.jpg scan_box=540,1189,1449,1318 size=700x99
2026-12-02 08:27:57 UTC  CROP  P13 P13_c01.jpg scan_box=1153,1311,1578,1427 size=700x191
2026-12-02 08:27:57 UTC  CROP  P14 P14_c01.jpg scan_box=808,1531,1022,1617 size=700x281
2026-12-02 08:27:57 UTC  CROP  P15 P15_c01.jpg scan_box=798,1580,1025,1664 size=700x259
2026-12-02 08:27:57 UTC  CROP  P16 P16_c01.jpg scan_box=1335,1468,1657,1560 size=700x200
2026-12-02 08:27:57 UTC  CROP  P17 P17_c01.jpg scan_box=537,1640,1114,1838 size=700x240
2026-12-02 08:27:57 UTC  CROP  P19 P19_c01.jpg scan_box=976,1755,1284,1848 size=700x211
2026-12-02 08:27:58 UTC  CROP  P21 P21_c01.jpg scan_box=631,1873,791,1937 size=700x280
2026-12-02 08:27:58 UTC  CROP  P22 P22_c01.jpg scan_box=1048,1799,1511,1903 size=700x157
2026-12-02 08:27:58 UTC  CROP  P24 P24_c01.jpg scan_box=652,1905,1263,2005 size=700x115
2026-12-02 08:27:58 UTC  CROP  P25 P25_c01.jpg scan_box=1196,1069,1656,1199 size=700x198 on=G06
2026-12-02 08:27:58 UTC  CROP  P29 P29_c01.jpg scan_box=35,1989,193,2221 size=477x700 on=page.jpg
2026-12-02 08:29:30 UTC  READINGS  places=23 letters=45 seen_sha256=04cdfe1790ca96884d1976d21c7af7460f4a3e0fbde81ece758956b3480e7a0e
2026-12-02 08:31:00 UTC  CROP  P09 P09_c02.jpg scan_box=296,756,781,930 size=700x251
2026-12-02 08:31:00 UTC  CROP  P08 P08_c02.jpg scan_box=443,663,898,730 size=700x103
2026-12-02 08:31:00 UTC  CROP  P03 P03_c04.jpg scan_box=345,60,1045,124 size=700x64
2026-12-02 08:31:00 UTC  CROP  P29 P29_c02.jpg scan_box=340,1336,704,1525 size=700x363 on=G06
2026-12-02 08:31:01 UTC  CROP  X01 X01_c01.jpg scan_box=340,1348,703,1528 size=700x347 on=G06
2026-12-02 08:31:52 UTC  CROP  X02 X02_c01.jpg scan_box=1376,1641,1609,1748 size=700x321 on=G07
2026-12-02 08:31:52 UTC  CROP  P20 P20_c01.jpg scan_box=351,1876,598,1965 size=700x252
2026-12-02 08:34:55 UTC  APPLY  places=23 changed=14 page_sha256=809a479bca1ad2369f71381cdd634e97b98a704b04588bfc3781f1dd18ca0a4b answers_sha256=cf773127e61d714d988e94f18f98f895b072dcaee0adc8a945755a653fe70844 unknown_commands=3
2026-12-02 08:34:55 UTC  DONE  all conditions hold
2026-12-02 08:36:24 UTC  DONE  all conditions hold
2026-12-02 09:02:07 UTC  DONE  all conditions hold
```
