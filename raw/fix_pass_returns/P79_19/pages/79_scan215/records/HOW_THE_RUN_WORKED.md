# How the run worked: P79_19_79_215

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_19_79_215

Page: cote 79, scan 215. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:07:07 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=30
2026-12-02 08:08:12 UTC  CROP  P02 P02_c01.jpg scan_box=302,286,406,366 size=700x538
2026-12-02 08:08:12 UTC  CROP  P03 P03_c01.jpg scan_box=474,383,862,484 size=700x182
2026-12-02 08:08:12 UTC  CROP  P03 P03_c02.jpg scan_box=866,365,1019,474 size=700x499
2026-12-02 08:08:12 UTC  CROP  P03 P03_c03.jpg scan_box=1388,352,1654,456 size=700x274
2026-12-02 08:08:12 UTC  CROP  P04 P04_c01.jpg scan_box=1299,536,1609,624 size=700x199
2026-12-02 08:08:12 UTC  CROP  P06 P06_c01.jpg scan_box=524,757,826,865 size=700x250
2026-12-02 08:08:12 UTC  CROP  P08 P08_c01.jpg scan_box=312,950,545,1071 size=700x364
2026-12-02 08:08:13 UTC  CROP  P09 P09_c01.jpg scan_box=1145,912,1287,997 size=700x419
2026-12-02 08:08:13 UTC  CROP  P10 P10_c01.jpg scan_box=1418,978,1641,1071 size=700x292
2026-12-02 08:08:13 UTC  CROP  P11 P11_c01.jpg scan_box=721,1181,897,1287 size=700x422
2026-12-02 08:08:13 UTC  CROP  P12 P12_c01.jpg scan_box=669,1299,754,1379 size=700x659
2026-12-02 08:08:13 UTC  CROP  P13 P13_c01.jpg scan_box=756,1259,890,1361 size=700x533
2026-12-02 08:08:13 UTC  CROP  P14 P14_c01.jpg scan_box=1011,1235,1355,1321 size=700x175
2026-12-02 08:08:14 UTC  CROP  P16 P16_c01.jpg scan_box=324,1483,507,1571 size=700x337
2026-12-02 08:08:14 UTC  CROP  P17 P17_c01.jpg scan_box=854,1451,1030,1532 size=700x322
2026-12-02 08:08:14 UTC  CROP  P18 P18_c01.jpg scan_box=1167,1473,1394,1583 size=700x339
2026-12-02 08:08:14 UTC  CROP  P21 P21_c01.jpg scan_box=1415,1698,1624,1786 size=700x295
2026-12-02 08:08:14 UTC  CROP  P22 P22_c01.jpg scan_box=329,1927,479,2008 size=700x378
2026-12-02 08:08:14 UTC  CROP  P23 P23_c01.jpg scan_box=345,2008,590,2075 size=700x191
2026-12-02 08:08:15 UTC  CROP  P25 P25_c01.jpg scan_box=931,1951,1120,2030 size=700x293
2026-12-02 08:08:15 UTC  CROP  P26 P26_c01.jpg scan_box=1224,1872,1612,1987 size=700x207
2026-12-02 08:08:15 UTC  CROP  P27 P27_c01.jpg scan_box=573,1992,1109,2135 size=700x187
2026-12-02 08:08:15 UTC  CROP  P27 P27_c02.jpg scan_box=1021,1974,1570,2053 size=700x101
2026-12-02 08:08:15 UTC  CROP  P27 P27_c03.jpg scan_box=336,2122,828,2232 size=700x157
2026-12-02 08:08:15 UTC  CROP  P28 P28_c01.jpg scan_box=1076,2075,1277,2139 size=700x223
2026-12-02 08:08:16 UTC  CROP  P30 P30_c01.jpg scan_box=863,2254,1537,2327 size=700x76
2026-12-02 08:09:11 UTC  READINGS  places=22 letters=43 seen_sha256=ef0fa68dc786ae7512bcb6f7cb804a70dd540ad25401d907b609cf30059523bf
2026-12-02 08:10:11 UTC  CROP  P28 P28_c02.jpg scan_box=1100,2101,1381,2174 size=700x182
2026-12-02 08:10:11 UTC  CROP  P27 P27_c04.jpg scan_box=899,2098,1087,2163 size=700x242
2026-12-02 08:12:12 UTC  APPLY  places=22 changed=7 page_sha256=f0ecdf3ccca54c22cfd241c324a770297e0f2a579f031e29edc641e3d4167578 answers_sha256=ff136c380895dbd3094cf59a33b8f88543bb6b6d4773c6902ebc37f2ca836ca4 unknown_commands=0
2026-12-02 08:12:12 UTC  DONE  all conditions hold
2026-12-02 08:28:40 UTC  DONE  all conditions hold
```
