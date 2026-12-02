# How the run worked: Q88_02_88_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_02_88_011

Page: cote 88, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:36 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=30
2026-12-02 11:45:22 UTC  CROP  P02 P02_c01.jpg scan_box=403,56,689,132 size=700x186
2026-12-02 11:45:22 UTC  CROP  P06 P06_c01.jpg scan_box=1206,573,1584,651 size=700x144
2026-12-02 11:45:22 UTC  CROP  P07 P07_c01.jpg scan_box=304,747,557,833 size=700x238
2026-12-02 11:45:23 UTC  CROP  P09 P09_c01.jpg scan_box=759,808,1099,910 size=700x210
2026-12-02 11:45:23 UTC  CROP  P10 P10_c01.jpg scan_box=1229,837,1535,901 size=700x146
2026-12-02 11:45:23 UTC  CROP  P11 P11_c01.jpg scan_box=1344,898,1673,1009 size=700x236
2026-12-02 11:45:23 UTC  CROP  P11 P11_c02.jpg scan_box=179,1004,388,1097 size=700x311
2026-12-02 11:45:23 UTC  CROP  P12 P12_c01.jpg scan_box=193,1034,834,1114 size=700x87
2026-12-02 11:45:24 UTC  CROP  P13 P13_c01.jpg scan_box=436,1106,544,1196 size=700x583
2026-12-02 11:45:24 UTC  CROP  P14 P14_c01.jpg scan_box=467,1342,632,1445 size=700x437
2026-12-02 11:45:24 UTC  CROP  P15 P15_c01.jpg scan_box=647,1332,1001,1423 size=700x180
2026-12-02 11:45:24 UTC  CROP  P17 P17_c01.jpg scan_box=1255,1338,1390,1429 size=700x472
2026-12-02 11:45:24 UTC  CROP  P20 P20_c01.jpg scan_box=217,1581,574,1661 size=700x157
2026-12-02 11:45:25 UTC  CROP  P22 P22_c01.jpg scan_box=1224,1570,1374,1658 size=700x411
2026-12-02 11:45:25 UTC  CROP  P23 P23_c01.jpg scan_box=303,1670,849,1780 size=700x141
2026-12-02 11:45:25 UTC  CROP  P24 P24_c01.jpg scan_box=810,1772,1227,1965 size=700x324
2026-12-02 11:45:25 UTC  CROP  P24 P24_c02.jpg scan_box=1145,1808,1616,1971 size=700x242
2026-12-02 11:45:26 UTC  CROP  P25 P25_c01.jpg scan_box=198,1923,334,2006 size=700x427
2026-12-02 11:45:26 UTC  CROP  P27 P27_c01.jpg scan_box=807,1964,900,2042 size=700x587
2026-12-02 11:45:26 UTC  CROP  P28 P28_c01.jpg scan_box=780,2045,1011,2132 size=700x264
2026-12-02 11:45:26 UTC  CROP  P29 P29_c01.jpg scan_box=1384,2124,1486,2226 size=700x700
2026-12-02 11:45:27 UTC  CROP  P30 P30_c01.jpg scan_box=238,2276,343,2345 size=700x460
2026-12-02 11:47:24 UTC  CROP  P04 P04_c01.jpg scan_box=630,581,756,648 size=700x372
2026-12-02 11:47:24 UTC  CROP  P24 P24_c03.jpg scan_box=909,1905,1374,1983 size=700x117
2026-12-02 11:48:54 UTC  READINGS  places=23 letters=45 seen_sha256=3a3ce1df313ec55d47d8f57b6b10be27e3149f1c12aeffd0622460f4428e29da
2026-12-02 11:50:31 UTC  CROP  P06 P06_c02.jpg scan_box=1417,576,1649,640 size=700x193
2026-12-02 11:50:31 UTC  CROP  X01 X01_c01.jpg scan_box=1323,1281,1505,1428 size=700x565 on=G03
2026-12-02 11:52:51 UTC  APPLY  places=23 changed=8 page_sha256=746b697297c52cb932df7eeb548e83ee800b3c9ce48ada505fb747d2bb2c538d answers_sha256=7fec8a513fa5ca79ee5fa6c10a0f0b59139f612eb18c07a3e403316f9fefb57b unknown_commands=0
2026-12-02 11:52:52 UTC  DONE  all conditions hold
2026-12-02 12:17:24 UTC  DONE  all conditions hold
2026-12-02 12:18:57 UTC  DONE  all conditions hold
```
