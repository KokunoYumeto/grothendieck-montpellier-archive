# How the run worked: Q1_41_1_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_41_1_032

Page: cote 1, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:27 UTC  PLACES  places=24 pictures=6 his=7 placed_by_map=28
2026-12-02 09:20:43 UTC  CROP  P01 P01_c01.jpg scan_box=407,45,804,153 size=700x190
2026-12-02 09:20:43 UTC  CROP  P01 P01_c02.jpg scan_box=1165,66,1692,156 size=700x120
2026-12-02 09:20:43 UTC  CROP  P04 P04_c01.jpg scan_box=663,255,796,329 size=700x389
2026-12-02 09:20:43 UTC  CROP  P05 P05_c01.jpg scan_box=828,250,1018,322 size=700x265
2026-12-02 09:20:44 UTC  CROP  P06 P06_c01.jpg scan_box=302,317,725,396 size=700x131
2026-12-02 09:20:44 UTC  CROP  P08 P08_c01.jpg scan_box=543,404,854,493 size=700x200
2026-12-02 09:20:44 UTC  CROP  P09 P09_c01.jpg scan_box=608,624,915,715 size=700x207
2026-12-02 09:20:44 UTC  CROP  P09 P09_c02.jpg scan_box=1351,606,1744,699 size=700x166
2026-12-02 09:20:44 UTC  CROP  P11 P11_c01.jpg scan_box=731,776,1187,914 size=700x212
2026-12-02 09:20:44 UTC  CROP  P12 P12_c01.jpg scan_box=1128,913,1358,990 size=700x234
2026-12-02 09:20:45 UTC  CROP  P13 P13_c01.jpg scan_box=1365,906,1620,994 size=700x242
2026-12-02 09:20:45 UTC  CROP  P14 P14_c01.jpg scan_box=321,960,643,1059 size=700x215
2026-12-02 09:20:45 UTC  CROP  P15 P15_c01.jpg scan_box=337,1061,917,1164 size=700x124
2026-12-02 09:20:45 UTC  CROP  P17 P17_c01.jpg scan_box=416,1247,595,1328 size=700x317
2026-12-02 09:20:45 UTC  CROP  P19 P19_c01.jpg scan_box=1160,1276,1429,1369 size=700x242
2026-12-02 09:20:45 UTC  CROP  P21 P21_c01.jpg scan_box=276,1372,770,1446 size=700x105
2026-12-02 09:20:46 UTC  CROP  P24 P24_c01.jpg scan_box=237,1556,727,1668 size=700x160
2026-12-02 09:20:46 UTC  CROP  P24 P24_c02.jpg scan_box=795,1562,1029,1676 size=700x341
2026-12-02 09:20:46 UTC  CROP  P24 P24_c03.jpg scan_box=1035,1568,1536,1687 size=700x166
2026-12-02 09:20:46 UTC  CROP  P25 P25_c01.jpg scan_box=532,1682,986,1790 size=700x167
2026-12-02 09:20:46 UTC  CROP  P25 P25_c02.jpg scan_box=1007,1688,1545,1923 size=700x306
2026-12-02 09:20:46 UTC  CROP  P25 P25_c03.jpg scan_box=830,1937,1456,2058 size=700x135
2026-12-02 09:20:46 UTC  CROP  P26 P26_c01.jpg scan_box=656,2258,1105,2330 size=700x112
2026-12-02 09:20:47 UTC  CROP  P28 P28_c01.jpg scan_box=1032,2302,1350,2396 size=700x207
2026-12-02 09:20:47 UTC  CROP  P28 P28_c02.jpg scan_box=1037,2392,1315,2480 size=700x222
2026-12-02 09:20:47 UTC  CROP  P28 P28_c03.jpg scan_box=1297,2398,1544,2479 size=700x230
2026-12-02 09:20:47 UTC  CROP  X01 X01_c01.jpg scan_box=274,714,650,856 size=700x264 on=G02
2026-12-02 09:23:20 UTC  READINGS  places=24 letters=48 seen_sha256=62f76a0df9b1484cacfea59badcec2472693cb3282ecca9d701434def50b7bc2
2026-12-02 09:24:25 UTC  CROP  X01 X01_c02.jpg scan_box=838,714,1395,801 size=700x109 on=G02
2026-12-02 09:24:25 UTC  CROP  P11 P11_c02.jpg scan_box=776,847,917,917 size=700x348
2026-12-02 09:24:25 UTC  CROP  P28 P28_c04.jpg scan_box=1299,2416,1380,2466 size=700x432
2026-12-02 09:24:25 UTC  CROP  P21 P21_c02.jpg scan_box=524,1378,869,1446 size=700x138
2026-12-02 09:29:44 UTC  APPLY  places=24 changed=10 page_sha256=800411f0390d58875137aa642ef30f0acdf5bae9d169c18477ef7c81b67b5238 answers_sha256=602c314c72c513dc71bd22af5cba27f8b81455420aee183e3885456a1a4ba34b unknown_commands=0
2026-12-02 09:29:44 UTC  DONE  all conditions hold
2026-12-02 09:32:08 UTC  DONE  all conditions hold
```
