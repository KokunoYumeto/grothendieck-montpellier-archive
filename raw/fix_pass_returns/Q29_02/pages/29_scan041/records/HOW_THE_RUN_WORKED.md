# How the run worked: Q29_02_29_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_02_29_041

Page: cote 29, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:33 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=28
2026-12-03 15:22:25 UTC  CROP  P02 P02_c01.jpg scan_box=609,212,817,277 size=700x219
2026-12-03 15:22:25 UTC  CROP  P03 P03_c01.jpg scan_box=670,343,806,406 size=700x324 on=G02
2026-12-03 15:22:26 UTC  CROP  P04 P04_c01.jpg scan_box=635,400,862,724 size=490x700
2026-12-03 15:22:26 UTC  CROP  P04 P04_c02.jpg scan_box=933,409,1218,605 size=700x481
2026-12-03 15:22:26 UTC  CROP  P07 P07_c01.jpg scan_box=541,1001,788,1052 size=700x145
2026-12-03 15:22:27 UTC  CROP  P09 P09_c01.jpg scan_box=747,1131,1200,1202 size=700x110
2026-12-03 15:22:27 UTC  CROP  P10 P10_c01.jpg scan_box=226,1216,874,1327 size=700x120
2026-12-03 15:22:28 UTC  CROP  P11 P11_c01.jpg scan_box=514,1311,743,1403 size=700x281
2026-12-03 15:22:28 UTC  CROP  P12 P12_c01.jpg scan_box=843,1309,1018,1374 size=700x260
2026-12-03 15:22:28 UTC  CROP  P14 P14_c01.jpg scan_box=1143,1536,1408,1607 size=700x188
2026-12-03 15:22:29 UTC  CROP  P15 P15_c01.jpg scan_box=1081,1678,1300,1744 size=700x211
2026-12-03 15:22:29 UTC  CROP  P16 P16_c01.jpg scan_box=741,1719,1043,1809 size=700x209
2026-12-03 15:22:59 UTC  CROP  P17 P17_c01.jpg scan_box=320,1843,508,1925 size=700x305
2026-12-03 15:22:59 UTC  CROP  P18 P18_c01.jpg scan_box=533,1840,656,1905 size=700x370
2026-12-03 15:23:00 UTC  CROP  P19 P19_c01.jpg scan_box=1025,1797,1131,1875 size=700x515
2026-12-03 15:23:00 UTC  CROP  P20 P20_c01.jpg scan_box=678,1877,887,1953 size=700x255
2026-12-03 15:23:01 UTC  CROP  P21 P21_c01.jpg scan_box=950,1870,1022,1916 size=700x447
2026-12-03 15:23:01 UTC  CROP  P22 P22_c01.jpg scan_box=1033,1826,1355,1921 size=700x207
2026-12-03 15:23:02 UTC  CROP  P23 P23_c01.jpg scan_box=708,1932,901,2008 size=700x276
2026-12-03 15:23:02 UTC  CROP  P24 P24_c01.jpg scan_box=922,1893,1487,1983 size=700x112
2026-12-03 15:23:03 UTC  CROP  P25 P25_c01.jpg scan_box=1459,1936,1665,1994 size=700x197
2026-12-03 15:23:03 UTC  CROP  P26 P26_c01.jpg scan_box=1517,2013,1664,2081 size=700x324
2026-12-03 15:23:04 UTC  CROP  P27 P27_c01.jpg scan_box=710,2053,1259,2127 size=700x94
2026-12-03 15:23:04 UTC  CROP  P28 P28_c01.jpg scan_box=223,1929,368,2124 size=521x700
2026-12-03 15:23:04 UTC  CROP  P29 P29_c01.jpg scan_box=1242,434,1681,614 size=700x287 on=page.jpg
2026-12-03 15:23:04 UTC  CROP  P30 P30_c01.jpg scan_box=1242,598,1681,1060 size=665x700 on=page.jpg
2026-12-03 15:23:05 UTC  CROP  P31 P31_c01.jpg scan_box=30,831,221,954 size=700x451 on=page.jpg
2026-12-03 15:24:12 UTC  CROP  P26 P26_c02.jpg scan_box=1365,1971,1666,2077 size=700x247
2026-12-03 15:25:23 UTC  READINGS  places=26 letters=49 seen_sha256=dee31dbdd0a596d560ef1a782db12f4225f8274146ea7fcc754fef76872ed34e
2026-12-03 15:29:40 UTC  CROP  P24 P24_c02.jpg scan_box=1249,1869,1656,1961 size=700x158 on=G06
2026-12-03 15:29:40 UTC  CROP  X01 X01_c01.jpg scan_box=1220,1394,1478,1479 size=700x231 on=G05
2026-12-03 15:32:40 UTC  APPLY  places=26 changed=14 page_sha256=4a4404827b2904241f3f4b50ae15b28344f9367984fc4df27d8c65d4ac3ca4a0 answers_sha256=b7bd31d5b8820b8914b64042bf8e5bf9463c49e94c51ca738572623b901e98fe unknown_commands=0
2026-12-03 15:32:41 UTC  DONE  all conditions hold
```
