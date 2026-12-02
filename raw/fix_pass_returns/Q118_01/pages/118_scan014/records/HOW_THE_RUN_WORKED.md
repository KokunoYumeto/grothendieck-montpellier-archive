# How the run worked: Q118_01_118_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_01_118_014

Page: cote 118, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 20:03:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:57:09 UTC  PLACES  places=13 pictures=2 his=0 placed_by_map=5
2026-12-02 19:57:54 UTC  CROP  P01 P01_c01.jpg scan_box=157,41,733,281 size=700x292
2026-12-02 19:57:55 UTC  CROP  P01 P01_c02.jpg scan_box=863,45,1251,276 size=700x417
2026-12-02 19:57:55 UTC  CROP  P01 P01_c03.jpg scan_box=849,263,1543,416 size=700x154
2026-12-02 19:57:55 UTC  CROP  P02 P02_c01.jpg scan_box=137,471,792,754 size=700x302
2026-12-02 19:57:56 UTC  CROP  P04 P04_c01.jpg scan_box=108,906,342,1009 size=700x308 on=G01
2026-12-02 19:57:56 UTC  CROP  P05 P05_c01.jpg scan_box=647,740,1099,964 size=700x347 on=G01
2026-12-02 19:57:57 UTC  CROP  P06 P06_c01.jpg scan_box=397,1147,756,1250 size=700x201 on=G01
2026-12-02 19:57:57 UTC  CROP  P07 P07_c01.jpg scan_box=895,1162,1084,1236 size=700x274 on=G01
2026-12-02 19:57:57 UTC  CROP  P08 P08_c01.jpg scan_box=1038,1150,1422,1261 size=700x202 on=G01
2026-12-02 19:57:58 UTC  CROP  P09 P09_c01.jpg scan_box=734,988,925,1084 size=700x352 on=G01
2026-12-02 19:57:58 UTC  CROP  P10 P10_c01.jpg scan_box=453,1260,709,1358 size=700x268
2026-12-02 19:57:58 UTC  CROP  P11 P11_c01.jpg scan_box=923,1260,1180,1347 size=700x237
2026-12-02 19:57:59 UTC  CROP  P12 P12_c01.jpg scan_box=384,1360,737,1463 size=700x204
2026-12-02 19:57:59 UTC  CROP  P12 P12_c02.jpg scan_box=396,1453,744,1595 size=700x286
2026-12-02 19:57:59 UTC  CROP  P13 P13_c01.jpg scan_box=927,1365,1238,1456 size=700x205
2026-12-02 19:58:00 UTC  CROP  P13 P13_c02.jpg scan_box=1246,1362,1425,1448 size=700x336
2026-12-02 19:58:00 UTC  CROP  P14 P14_c01.jpg scan_box=1235,13,1728,208 size=700x277 on=G01
2026-12-02 19:59:12 UTC  CROP  P01 P01_c04.jpg scan_box=157,274,794,477 size=700x223
2026-12-02 19:59:12 UTC  CROP  P01 P01_c05.jpg scan_box=1136,157,1283,262 size=700x500
2026-12-02 19:59:13 UTC  CROP  P06 P06_c02.jpg scan_box=499,1150,647,1238 size=700x416 on=G01
2026-12-02 19:59:13 UTC  CROP  P09 P09_c02.jpg scan_box=734,1372,892,1463 size=700x403 on=G01
2026-12-02 19:59:14 UTC  CROP  P13 P13_c03.jpg scan_box=1171,1364,1246,1446 size=640x700
2026-12-02 20:00:13 UTC  READINGS  places=13 letters=26 seen_sha256=792b714f9d1197403c1e837b2544a49ff6d31d51e7a3df33780a2e95cac92fa6
2026-12-02 20:01:54 UTC  CROP  P09 P09_c03.jpg scan_box=757,1339,867,1380 size=700x261
2026-12-02 20:03:22 UTC  APPLY  places=13 changed=9 page_sha256=8c635d274c8dcdfd73b0ed52334d8bd37bb3d7f9fd51749ef7c80a74a4af3447 answers_sha256=c1b4e990da8cef27363a4f478ad98627f8106928f462059eaf55b5f8b59686c5 unknown_commands=0
2026-12-02 20:03:22 UTC  DONE  all conditions hold
2026-12-02 20:03:58 UTC  DONE  all conditions hold
```
