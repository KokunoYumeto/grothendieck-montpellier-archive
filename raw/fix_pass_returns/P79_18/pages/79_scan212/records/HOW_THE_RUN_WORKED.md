# How the run worked: P79_18_79_212

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_18_79_212

Page: cote 79, scan 212. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:17:47 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=21
2026-12-02 08:19:26 UTC  CROP  P01 P01_c01.jpg scan_box=768,110,1232,194 size=700x127
2026-12-02 08:19:26 UTC  CROP  P02 P02_c01.jpg scan_box=551,249,898,397 size=700x299
2026-12-02 08:19:26 UTC  CROP  P02 P02_c02.jpg scan_box=817,366,1297,473 size=700x156
2026-12-02 08:19:27 UTC  CROP  P03 P03_c01.jpg scan_box=324,801,439,904 size=700x627
2026-12-02 08:19:27 UTC  CROP  P05 P05_c01.jpg scan_box=330,978,691,1095 size=700x227
2026-12-02 08:19:27 UTC  CROP  P05 P05_c02.jpg scan_box=1055,920,1228,1035 size=700x465
2026-12-02 08:19:27 UTC  CROP  P05 P05_c03.jpg scan_box=1212,918,1659,1062 size=700x226
2026-12-02 08:19:27 UTC  CROP  P06 P06_c01.jpg scan_box=326,1088,764,1198 size=700x176
2026-12-02 08:19:27 UTC  CROP  P08 P08_c01.jpg scan_box=597,1221,739,1326 size=700x518
2026-12-02 08:19:27 UTC  CROP  P08 P08_c02.jpg scan_box=595,1295,900,1413 size=700x271
2026-12-02 08:19:28 UTC  CROP  P08 P08_c03.jpg scan_box=761,1347,1425,1480 size=700x140
2026-12-02 08:19:28 UTC  CROP  P08 P08_c04.jpg scan_box=1275,1271,1591,1385 size=700x253
2026-12-02 08:19:28 UTC  CROP  P09 P09_c01.jpg scan_box=608,1675,1070,1799 size=700x188
2026-12-02 08:19:28 UTC  CROP  P10 P10_c01.jpg scan_box=1424,1599,1624,1704 size=700x368
2026-12-02 08:19:28 UTC  CROP  P11 P11_c01.jpg scan_box=283,1772,525,1887 size=700x333
2026-12-02 08:19:28 UTC  CROP  P11 P11_c02.jpg scan_box=668,1758,961,1880 size=700x291
2026-12-02 08:19:29 UTC  CROP  P12 P12_c01.jpg scan_box=533,1936,952,2140 size=700x341 on=G05
2026-12-02 08:19:29 UTC  CROP  P15 P15_c01.jpg scan_box=1322,2001,1461,2080 size=700x398
2026-12-02 08:19:29 UTC  CROP  P17 P17_c01.jpg scan_box=1168,2056,1292,2114 size=700x327 on=G05
2026-12-02 08:19:29 UTC  CROP  P19 P19_c01.jpg scan_box=1355,2052,1518,2125 size=700x313
2026-12-02 08:19:29 UTC  CROP  P20 P20_c01.jpg scan_box=296,2121,782,2258 size=700x197
2026-12-02 08:19:29 UTC  CROP  P21 P21_c01.jpg scan_box=1122,2091,1442,2179 size=700x192
2026-12-02 08:19:30 UTC  CROP  P22 P22_c01.jpg scan_box=257,1467,439,1681 size=595x700
2026-12-02 08:21:21 UTC  READINGS  places=18 letters=35 seen_sha256=ccc4b747e83e98de9f4e76aa6f41742e6178d4c472262196953dfd2e65a4bf50
2026-12-02 08:21:44 UTC  CROP  P01 P01_c02.jpg scan_box=271,136,349,200 size=700x574
2026-12-02 08:25:40 UTC  APPLY  places=18 changed=8 page_sha256=e5307fbad2833d1def2c1d81c39f76b492586cd69bb0c5c7d3e344d3e08ad539 answers_sha256=01b291b3576053d2395be1236057edaaed5edd5c881740b2dfd635c72fbd9d39 unknown_commands=0
2026-12-02 08:25:40 UTC  DONE  all conditions hold
2026-12-02 08:26:58 UTC  APPLY  places=18 changed=8 page_sha256=e5307fbad2833d1def2c1d81c39f76b492586cd69bb0c5c7d3e344d3e08ad539 answers_sha256=52da566a060fb851bd8aefd3760c6e7ce47ace1f83760d084b9ec4bec936d748 unknown_commands=0
2026-12-02 08:26:58 UTC  DONE  all conditions hold
2026-12-02 08:28:10 UTC  DONE  all conditions hold
```
