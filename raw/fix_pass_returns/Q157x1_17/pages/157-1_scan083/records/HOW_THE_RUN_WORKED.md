# How the run worked: Q157x1_17_157-1_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_17_157-1_083

Page: cote 157-1, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:01 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-03 15:23:21 UTC  CROP  P03 P03_c01.jpg scan_box=854,260,1015,342 size=700x357
2026-12-03 15:23:21 UTC  CROP  P04 P04_c01.jpg scan_box=569,343,1087,436 size=700x126
2026-12-03 15:23:22 UTC  CROP  P05 P05_c01.jpg scan_box=1237,440,1352,507 size=700x408
2026-12-03 15:23:22 UTC  CROP  P06 P06_c01.jpg scan_box=417,510,857,613 size=700x164
2026-12-03 15:23:22 UTC  CROP  P06 P06_c02.jpg scan_box=934,517,1352,626 size=700x183
2026-12-03 15:23:23 UTC  CROP  P07 P07_c01.jpg scan_box=651,667,940,796 size=700x312
2026-12-03 15:23:23 UTC  CROP  P08 P08_c01.jpg scan_box=815,837,983,997 size=700x667
2026-12-03 15:23:23 UTC  CROP  P08 P08_c02.jpg scan_box=991,809,1350,995 size=700x363
2026-12-03 15:23:23 UTC  CROP  P10 P10_c01.jpg scan_box=1039,1061,1204,1129 size=700x288
2026-12-03 15:23:24 UTC  CROP  P11 P11_c01.jpg scan_box=522,1157,916,1253 size=700x171
2026-12-03 15:23:24 UTC  CROP  P11 P11_c02.jpg scan_box=967,1150,1387,1318 size=700x280
2026-12-03 15:23:24 UTC  CROP  P11 P11_c03.jpg scan_box=1367,1145,1652,1366 size=700x543
2026-12-03 15:23:25 UTC  CROP  P13 P13_c01.jpg scan_box=548,1634,1330,1780 size=700x131
2026-12-03 15:23:25 UTC  CROP  P13 P13_c02.jpg scan_box=776,1748,1556,1968 size=700x197
2026-12-03 15:23:25 UTC  CROP  P14 P14_c01.jpg scan_box=218,1974,358,2074 size=700x500
2026-12-03 15:23:26 UTC  CROP  P15 P15_c01.jpg scan_box=498,1977,1008,2133 size=700x214
2026-12-03 15:23:26 UTC  CROP  P15 P15_c02.jpg scan_box=1021,1985,1495,2102 size=700x173
2026-12-03 15:23:26 UTC  CROP  P16 P16_c01.jpg scan_box=584,2220,1130,2326 size=700x136
2026-12-03 15:23:26 UTC  CROP  P17 P17_c01.jpg scan_box=1226,2218,1565,2322 size=700x215
2026-12-03 15:23:27 UTC  CROP  P18 P18_c01.jpg scan_box=7,0,578,654 size=611x700 on=page.jpg
2026-12-03 15:25:10 UTC  READINGS  places=14 letters=14 seen_sha256=71a7c57428529f6a88955da514748778b8b3dcfc2b9f2b3bb73b6ba974e6894a
2026-12-03 15:26:31 UTC  CROP  P11 P11_c04.jpg scan_box=860,1150,945,1250 size=595x700
2026-12-03 15:26:31 UTC  CROP  P13 P13_c03.jpg scan_box=999,1627,1107,1731 size=700x674
2026-12-03 15:26:31 UTC  CROP  X01 X01_c01.jpg scan_box=423,450,575,527 size=700x355 on=G02
2026-12-03 15:27:55 UTC  APPLY  places=14 changed=13 page_sha256=25fb90b04ac8074b17f8cf9470c5a9788ce8260660d17046f3c0a425946d3af6 answers_sha256=fd5c7f982d94603334ac544073092abeffb673c3c08dced6d0c283d941d99d58 unknown_commands=0
2026-12-03 15:27:55 UTC  DONE  all conditions hold
```
