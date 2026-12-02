# How the run worked: Q33_03_33_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_03_33_056

Page: cote 33, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:58 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=20
2026-12-02 11:32:49 UTC  CROP  P01 P01_c01.jpg scan_box=115,100,319,393 size=487x700
2026-12-02 11:32:49 UTC  CROP  P02 P02_c01.jpg scan_box=758,62,1018,147 size=700x229
2026-12-02 11:32:50 UTC  CROP  P03 P03_c01.jpg scan_box=730,223,1179,336 size=700x176
2026-12-02 11:32:50 UTC  CROP  P04 P04_c01.jpg scan_box=1068,181,1675,315 size=700x155
2026-12-02 11:32:50 UTC  CROP  P05 P05_c01.jpg scan_box=1327,328,1498,399 size=700x291
2026-12-02 11:32:50 UTC  CROP  P06 P06_c01.jpg scan_box=221,470,387,587 size=700x493
2026-12-02 11:32:50 UTC  CROP  P06 P06_c02.jpg scan_box=380,533,914,649 size=700x152
2026-12-02 11:32:50 UTC  CROP  P06 P06_c03.jpg scan_box=1027,460,1668,570 size=700x120
2026-12-02 11:32:50 UTC  CROP  P07 P07_c01.jpg scan_box=459,645,848,745 size=700x180
2026-12-02 11:32:51 UTC  CROP  P08 P08_c01.jpg scan_box=600,764,714,838 size=700x454
2026-12-02 11:32:51 UTC  CROP  P09 P09_c01.jpg scan_box=833,754,1020,839 size=700x318
2026-12-02 11:32:51 UTC  CROP  P10 P10_c01.jpg scan_box=522,952,870,1172 size=700x443
2026-12-02 11:32:51 UTC  CROP  P10 P10_c02.jpg scan_box=956,1011,1272,1168 size=700x348
2026-12-02 11:32:51 UTC  CROP  P10 P10_c03.jpg scan_box=1365,1015,1565,1097 size=700x287
2026-12-02 11:32:52 UTC  CROP  P11 P11_c01.jpg scan_box=1186,1243,1291,1313 size=700x467
2026-12-02 11:32:52 UTC  CROP  P12 P12_c01.jpg scan_box=816,1434,1105,1514 size=700x194
2026-12-02 11:32:52 UTC  CROP  P13 P13_c01.jpg scan_box=998,1334,1699,1492 size=700x158
2026-12-02 11:32:52 UTC  CROP  P14 P14_c01.jpg scan_box=972,1514,1137,1589 size=700x318
2026-12-02 11:32:52 UTC  CROP  P15 P15_c01.jpg scan_box=1354,1490,1664,1568 size=700x176
2026-12-02 11:32:52 UTC  CROP  P16 P16_c01.jpg scan_box=1549,1558,1716,1646 size=700x369
2026-12-02 11:32:53 UTC  CROP  P17 P17_c01.jpg scan_box=518,1714,892,1808 size=700x176
2026-12-02 11:32:53 UTC  CROP  P18 P18_c01.jpg scan_box=506,1962,999,2210 size=700x352
2026-12-02 11:32:53 UTC  CROP  P19 P19_c01.jpg scan_box=1133,2086,1475,2158 size=700x147
2026-12-02 11:34:23 UTC  CROP  X01 X01_c01.jpg scan_box=396,1195,925,1275 size=700x106 on=G02
2026-12-02 11:34:56 UTC  READINGS  places=19 letters=38 seen_sha256=a9cdd030db3e6ed544708458d0a6c775890a88f119de6b1983369e1d49a193eb
2026-12-02 11:38:39 UTC  APPLY  places=19 changed=12 page_sha256=baa6d142d828eeb0c42f737055965427bdacd4c83ae0b77c2579ea6f4896d6c1 answers_sha256=7bc87b27eb406735d59ee2ec92c1bb230bcf4d28972de38e80ce23b9515b9c90 unknown_commands=0
2026-12-02 11:38:39 UTC  DONE  all conditions hold
2026-12-02 12:09:02 UTC  DONE  all conditions hold
```
