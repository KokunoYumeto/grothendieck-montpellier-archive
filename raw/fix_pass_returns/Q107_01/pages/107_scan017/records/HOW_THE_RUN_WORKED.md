# How the run worked: Q107_01_107_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_01_107_017

Page: cote 107, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:29:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:15:37 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=7
2026-12-02 12:17:12 UTC  CROP  P01 P01_c01.jpg scan_box=363,121,634,337 size=700x558
2026-12-02 12:17:12 UTC  CROP  P02 P02_c01.jpg scan_box=903,311,1102,422 size=700x390
2026-12-02 12:17:12 UTC  CROP  P02 P02_c02.jpg scan_box=1465,303,1830,553 size=700x479
2026-12-02 12:17:13 UTC  CROP  P02 P02_c03.jpg scan_box=1824,306,2091,497 size=700x501
2026-12-02 12:17:13 UTC  CROP  P03 P03_c01.jpg scan_box=715,660,1233,847 size=700x253
2026-12-02 12:17:13 UTC  CROP  P03 P03_c02.jpg scan_box=1303,666,1850,831 size=700x211
2026-12-02 12:17:13 UTC  CROP  P04 P04_c01.jpg scan_box=852,893,1145,1006 size=700x270
2026-12-02 12:17:14 UTC  CROP  P04 P04_c02.jpg scan_box=1338,895,1610,995 size=700x257
2026-12-02 12:17:14 UTC  CROP  P05 P05_c01.jpg scan_box=1172,1048,1770,1182 size=700x157
2026-12-02 12:17:14 UTC  CROP  P06 P06_c01.jpg scan_box=442,1162,618,1233 size=700x282
2026-12-02 12:17:14 UTC  CROP  P07 P07_c01.jpg scan_box=1071,1197,1449,1319 size=700x226 on=G02
2026-12-02 12:17:15 UTC  CROP  P18 P18_c01.jpg scan_box=1469,143,1631,248 size=700x454 on=G01
2026-12-02 12:18:54 UTC  CROP  P08 P08_c01.jpg scan_box=1178,2056,1237,2155 size=417x700 on=M01
2026-12-02 12:18:54 UTC  CROP  P09 P09_c01.jpg scan_box=1173,1966,1236,2075 size=405x700 on=M01
2026-12-02 12:18:55 UTC  CROP  P10 P10_c01.jpg scan_box=1445,2343,1496,2531 size=190x700 on=M01
2026-12-02 12:18:55 UTC  CROP  P11 P11_c01.jpg scan_box=1446,1394,1537,1751 size=178x700 on=M01
2026-12-02 12:18:55 UTC  CROP  P12 P12_c01.jpg scan_box=1595,1773,1676,2226 size=125x700 on=M01
2026-12-02 12:18:55 UTC  CROP  P12 P12_c02.jpg scan_box=1598,1248,1690,1841 size=109x700 on=M01
2026-12-02 12:18:55 UTC  CROP  P13 P13_c01.jpg scan_box=1646,2166,1700,2719 size=68x700 on=M01
2026-12-02 12:18:56 UTC  CROP  P14 P14_c01.jpg scan_box=1831,1939,1903,2060 size=417x700 on=M01
2026-12-02 12:18:56 UTC  CROP  P15 P15_c01.jpg scan_box=1879,1832,1928,2232 size=86x700 on=M01
2026-12-02 12:18:56 UTC  CROP  P16 P16_c01.jpg scan_box=1856,1244,1959,1641 size=182x700 on=M01
2026-12-02 12:18:56 UTC  CROP  P16 P16_c02.jpg scan_box=1853,903,1949,1202 size=225x700 on=G02
2026-12-02 12:18:56 UTC  CROP  P17 P17_c01.jpg scan_box=1968,1532,2039,1872 size=146x700 on=M01
2026-12-02 12:22:11 UTC  READINGS  places=18 letters=35 seen_sha256=bc3ef2ded1cbd2ae3266adc648c8621849cd43dc1c58fd446d95bd3a88b123d3
2026-12-02 12:23:49 UTC  CROP  P02 P02_c04.jpg scan_box=1700,421,1957,565 size=700x392
2026-12-02 12:23:50 UTC  CROP  P02 P02_c05.jpg scan_box=1287,315,1475,412 size=700x361
2026-12-02 12:27:44 UTC  APPLY  places=18 changed=10 page_sha256=6ee96700b8b83f5f320c36deae0efd22fd6b5fcef264d0e0c825f8e637b2c3f1 answers_sha256=e6d2fd0e604dfd2c0e28535a54e8323d94cd0ed1cacab538aa437f717cdf404c unknown_commands=0
2026-12-02 12:27:44 UTC  DONE  all conditions hold
2026-12-02 12:29:49 UTC  DONE  all conditions hold
```
