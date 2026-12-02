# How the run worked: Q64_08_64_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_08_64_109

Page: cote 64, scan 109. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:05:20 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=25
2026-12-02 13:06:49 UTC  CROP  P03 P03_c01.jpg scan_box=257,215,605,354 size=700x280
2026-12-02 13:06:49 UTC  CROP  P07 P07_c01.jpg scan_box=1202,876,1295,948 size=700x542
2026-12-02 13:06:50 UTC  CROP  P08 P08_c01.jpg scan_box=1448,864,1616,956 size=700x383
2026-12-02 13:06:50 UTC  CROP  P09 P09_c01.jpg scan_box=379,1055,465,1157 size=590x700
2026-12-02 13:06:50 UTC  CROP  P10 P10_c01.jpg scan_box=1221,983,1663,1110 size=700x201
2026-12-02 13:06:51 UTC  CROP  P11 P11_c01.jpg scan_box=410,1145,887,1270 size=700x183
2026-12-02 13:06:51 UTC  CROP  P13 P13_c01.jpg scan_box=176,1327,360,1473 size=700x555
2026-12-02 13:06:51 UTC  CROP  P13 P13_c02.jpg scan_box=743,1326,1097,1563 size=700x469
2026-12-02 13:06:51 UTC  CROP  P14 P14_c01.jpg scan_box=571,1529,826,1682 size=700x420
2026-12-02 13:06:52 UTC  CROP  P16 P16_c01.jpg scan_box=1327,1545,1580,1688 size=700x396
2026-12-02 13:06:52 UTC  CROP  P17 P17_c01.jpg scan_box=1448,1614,1644,1683 size=700x246
2026-12-02 13:06:52 UTC  CROP  P19 P19_c01.jpg scan_box=238,1937,777,2015 size=700x101
2026-12-02 13:06:52 UTC  CROP  P20 P20_c01.jpg scan_box=240,2020,705,2120 size=700x151
2026-12-02 13:06:53 UTC  CROP  P22 P22_c01.jpg scan_box=1061,2023,1326,2123 size=700x264
2026-12-02 13:06:53 UTC  CROP  P23 P23_c01.jpg scan_box=273,2128,589,2235 size=700x237
2026-12-02 13:06:53 UTC  CROP  P25 P25_c01.jpg scan_box=645,2235,1005,2339 size=700x202
2026-12-02 13:06:53 UTC  CROP  P25 P25_c02.jpg scan_box=1213,2231,1463,2311 size=700x224
2026-12-02 13:09:24 UTC  CROP  P17 P17_c02.jpg scan_box=1399,1566,1675,1702 size=700x345 on=page.jpg
2026-12-02 13:09:59 UTC  READINGS  places=15 letters=29 seen_sha256=998cfbcd91030ad57cbc90f81efc2158810c8acdd6c91be4e9399adca1cc31c2
2026-12-02 13:13:26 UTC  CROP  X01 X01_c01.jpg scan_box=243,1212,378,1279 size=700x347 on=G03
2026-12-02 13:13:26 UTC  CROP  X02 X02_c01.jpg scan_box=915,1153,1012,1238 size=700x613 on=G03
2026-12-02 13:16:37 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 20 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 13:17:30 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 13:17:30 UTC  APPLY  places=15 changed=10 page_sha256=58c424e44735edead7571b45f6e4086bcd73a69cf254d3a424d8d00cfc4e62b7 answers_sha256=2225d5af4bd7767b7345ea497f7544f8f4b47e384fe9eddc70a8f5e992ae8c0c unknown_commands=0
2026-12-02 13:17:31 UTC  DONE  all conditions hold
2026-12-02 13:36:52 UTC  APPLY  places=15 changed=10 page_sha256=9f30c929869324521c1a3b7eae7c21f88f68a0302c4828f679697078d950d0db answers_sha256=07e91720f511d929a64c9078d673ac84ac316af1b280d2ff7b1fe137438db072 unknown_commands=0
2026-12-02 13:36:52 UTC  DONE  all conditions hold
2026-12-02 13:41:20 UTC  DONE  all conditions hold
```
