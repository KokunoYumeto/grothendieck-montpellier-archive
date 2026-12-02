# How the run worked: Q14_14_14_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_14_14_100

Page: cote 14, scan 100. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:45 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=15
2026-12-02 12:38:59 UTC  CROP  P01 P01_c01.jpg scan_box=190,57,305,141 size=700x511
2026-12-02 12:38:59 UTC  CROP  P01 P01_c02.jpg scan_box=194,295,453,388 size=700x251
2026-12-02 12:38:59 UTC  CROP  P02 P02_c01.jpg scan_box=192,471,434,572 size=700x292
2026-12-02 12:39:00 UTC  CROP  P02 P02_c02.jpg scan_box=586,469,815,550 size=700x248
2026-12-02 12:39:00 UTC  CROP  P03 P03_c01.jpg scan_box=175,599,279,674 size=700x505
2026-12-02 12:39:00 UTC  CROP  P04 P04_c01.jpg scan_box=662,594,906,696 size=700x293
2026-12-02 12:39:00 UTC  CROP  P06 P06_c01.jpg scan_box=613,751,1015,853 size=700x178
2026-12-02 12:39:01 UTC  CROP  P07 P07_c01.jpg scan_box=714,851,1001,986 size=700x329
2026-12-02 12:39:01 UTC  CROP  P08 P08_c01.jpg scan_box=318,1175,725,1286 size=700x191
2026-12-02 12:39:01 UTC  CROP  P08 P08_c02.jpg scan_box=1072,1021,1592,1165 size=700x194
2026-12-02 12:39:01 UTC  CROP  P09 P09_c01.jpg scan_box=1247,1248,1653,1332 size=700x145
2026-12-02 12:39:02 UTC  CROP  P10 P10_c01.jpg scan_box=1230,1329,1644,1422 size=700x157
2026-12-02 12:39:17 UTC  CROP  P11 P11_c01.jpg scan_box=179,1740,447,1857 size=700x306
2026-12-02 12:39:18 UTC  CROP  P11 P11_c02.jpg scan_box=594,1723,804,1821 size=700x327
2026-12-02 12:39:18 UTC  CROP  P12 P12_c01.jpg scan_box=866,1700,980,1784 size=700x516
2026-12-02 12:39:18 UTC  CROP  P14 P14_c01.jpg scan_box=1024,1767,1618,1867 size=700x118
2026-12-02 12:39:19 UTC  CROP  P14 P14_c02.jpg scan_box=1323,1841,1659,1922 size=700x169
2026-12-02 12:39:19 UTC  CROP  P15 P15_c01.jpg scan_box=766,1942,840,2017 size=691x700
2026-12-02 12:39:19 UTC  CROP  P16 P16_c01.jpg scan_box=1246,1977,1482,2079 size=700x303
2026-12-02 12:39:20 UTC  CROP  P17 P17_c01.jpg scan_box=858,1960,1044,2035 size=700x282
2026-12-02 12:39:20 UTC  CROP  P18 P18_c01.jpg scan_box=918,2026,1162,2106 size=700x230
2026-12-02 12:40:27 UTC  CROP  P08 P08_c03.jpg scan_box=1480,1070,1575,1133 size=700x464
2026-12-02 12:40:28 UTC  CROP  P01 P01_c03.jpg scan_box=608,68,737,133 size=700x353
2026-12-02 12:41:08 UTC  READINGS  places=16 letters=31 seen_sha256=cd8e4ce355bd9bb671e0324ba30a5b5229e0af07101aedc818770961a3cf2db9
2026-12-02 12:43:48 UTC  APPLY  places=16 changed=10 page_sha256=3e90651f1a00c101ef2b2f4723f2f3c9f7d02d6ff1b76c0e7c7bc1f71ae7c0d9 answers_sha256=2ad0be699704f51a127f9a209de6da38e6203e4b4e6b8c5f055d45b21a6688ef unknown_commands=0
2026-12-02 12:43:48 UTC  DONE  all conditions hold
2026-12-02 13:02:32 UTC  DONE  all conditions hold
```
