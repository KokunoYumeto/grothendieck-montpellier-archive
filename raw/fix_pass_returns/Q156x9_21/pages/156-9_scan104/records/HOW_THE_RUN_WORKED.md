# How the run worked: Q156x9_21_156-9_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_21_156-9_104

Page: cote 156-9, scan 104. Written by tools/done.py from out/progress.log, 2026-12-03 11:58:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:55:00 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=19
2026-12-03 11:55:36 UTC  CROP  P01 P01_c01.jpg scan_box=620,183,913,420 size=700x566
2026-12-03 11:55:37 UTC  CROP  P03 P03_c01.jpg scan_box=923,800,1285,900 size=700x193
2026-12-03 11:55:37 UTC  CROP  P03 P03_c02.jpg scan_box=927,885,1327,981 size=700x168
2026-12-03 11:55:37 UTC  CROP  P04 P04_c01.jpg scan_box=296,1060,482,1151 size=700x342
2026-12-03 11:55:37 UTC  CROP  P06 P06_c01.jpg scan_box=671,1114,1045,1234 size=700x225
2026-12-03 11:55:37 UTC  CROP  P06 P06_c02.jpg scan_box=1072,1107,1540,1212 size=700x157
2026-12-03 11:55:37 UTC  CROP  P08 P08_c01.jpg scan_box=1256,1257,1533,1346 size=700x225
2026-12-03 11:55:37 UTC  CROP  P09 P09_c01.jpg scan_box=650,1437,1029,1534 size=700x179 on=G03
2026-12-03 11:55:38 UTC  CROP  P09 P09_c02.jpg scan_box=1006,1394,1637,1508 size=700x126 on=G03
2026-12-03 11:55:38 UTC  CROP  P10 P10_c01.jpg scan_box=1360,1443,1667,1534 size=700x207
2026-12-03 11:55:38 UTC  CROP  P11 P11_c01.jpg scan_box=397,1610,513,1708 size=700x591
2026-12-03 11:55:38 UTC  CROP  P12 P12_c01.jpg scan_box=549,1604,649,1703 size=700x693
2026-12-03 11:55:38 UTC  CROP  P13 P13_c01.jpg scan_box=658,1601,966,1686 size=700x193
2026-12-03 11:55:38 UTC  CROP  P15 P15_c01.jpg scan_box=1458,1766,1602,1839 size=700x355
2026-12-03 11:55:38 UTC  CROP  P17 P17_c01.jpg scan_box=1285,1858,1412,1946 size=700x485
2026-12-03 11:55:38 UTC  CROP  P18 P18_c01.jpg scan_box=1165,2096,1494,2183 size=700x185
2026-12-03 11:55:39 UTC  CROP  P19 P19_c01.jpg scan_box=326,2224,775,2297 size=700x114
2026-12-03 11:56:39 UTC  CROP  P15 P15_c02.jpg scan_box=307,1957,602,2041 size=700x199 on=G04
2026-12-03 11:56:57 UTC  READINGS  places=14 letters=26 seen_sha256=ab756283c3ea3d627bde35bd7c0cc2142ca5ef3f150e6224a8befe12111a0c24
2026-12-03 11:57:42 UTC  CROP  P09 P09_c03.jpg scan_box=591,1514,797,1607 size=700x316 on=G03
2026-12-03 11:58:30 UTC  APPLY  places=14 changed=9 page_sha256=2b2b38bdd66e9a3aeb0cdf9bc655f2b26ef337e5a6643b6833d9e417e0d2793b answers_sha256=f351fd8d82efe91bdd9fdde3c1c7c4a4ef1eedc7b9c578377891dee69c119b90 unknown_commands=0
2026-12-03 11:58:30 UTC  DONE  all conditions hold
```
