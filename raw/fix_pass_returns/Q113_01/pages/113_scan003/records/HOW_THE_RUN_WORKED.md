# How the run worked: Q113_01_113_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q113_01_113_003

Page: cote 113, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 19:36:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 6 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:29:09 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=17
2026-12-02 19:30:19 UTC  CROP  P01 P01_c01.jpg scan_box=322,171,434,322 size=519x700
2026-12-02 19:30:20 UTC  CROP  P02 P02_c01.jpg scan_box=1404,143,1654,407 size=663x700
2026-12-02 19:30:20 UTC  CROP  P02 P02_c02.jpg scan_box=1925,156,2429,428 size=700x378
2026-12-02 19:30:21 UTC  CROP  P03 P03_c01.jpg scan_box=1599,515,1899,650 size=700x315
2026-12-02 19:30:21 UTC  CROP  P04 P04_c01.jpg scan_box=2229,515,2613,655 size=700x255
2026-12-02 19:30:22 UTC  CROP  P05 P05_c01.jpg scan_box=1495,625,2454,740 size=700x84
2026-12-02 19:30:22 UTC  CROP  P06 P06_c01.jpg scan_box=2756,615,2881,715 size=700x560
2026-12-02 19:30:23 UTC  CROP  P07 P07_c01.jpg scan_box=1584,753,1818,845 size=700x275
2026-12-02 19:30:24 UTC  CROP  P08 P08_c01.jpg scan_box=2109,746,2239,852 size=700x571
2026-12-02 19:30:25 UTC  CROP  P09 P09_c01.jpg scan_box=272,616,636,768 size=700x292
2026-12-02 19:30:26 UTC  CROP  P10 P10_c01.jpg scan_box=104,836,849,1129 size=700x275 on=G03
2026-12-02 19:30:27 UTC  CROP  P11 P11_c01.jpg scan_box=1185,828,1735,1235 size=700x518
2026-12-02 19:30:28 UTC  CROP  P12 P12_c01.jpg scan_box=2015,828,2906,1027 size=700x156
2026-12-02 19:30:29 UTC  CROP  P13 P13_c01.jpg scan_box=944,1238,1739,1356 size=700x104
2026-12-02 19:30:29 UTC  CROP  P14 P14_c01.jpg scan_box=157,1462,1127,1729 size=700x193
2026-12-02 19:30:29 UTC  CROP  P15 P15_c01.jpg scan_box=220,1794,1182,1895 size=700x73
2026-12-02 19:30:30 UTC  CROP  P16 P16_c01.jpg scan_box=1302,1875,1750,1973 size=700x153
2026-12-02 19:30:30 UTC  CROP  P17 P17_c01.jpg scan_box=1509,1970,2578,2079 size=700x71
2026-12-02 19:30:31 UTC  CROP  P18 P18_c01.jpg scan_box=77,2069,202,2194 size=700x700
2026-12-02 19:30:31 UTC  CROP  P20 P20_c01.jpg scan_box=2476,1690,2825,1941 size=700x503 on=G05
2026-12-02 19:30:59 UTC  CROP  P12 P12_c02.jpg scan_box=2569,996,2994,1187 size=700x315
2026-12-02 19:30:59 UTC  CROP  P12 P12_c03.jpg scan_box=2523,1209,2991,1400 size=700x286
2026-12-02 19:31:00 UTC  CROP  P13 P13_c02.jpg scan_box=1769,1489,2028,1717 size=700x616
2026-12-02 19:31:01 UTC  CROP  P10 P10_c02.jpg scan_box=97,1006,866,1366 size=700x328 on=G03
2026-12-02 19:31:02 UTC  CROP  P02 P02_c03.jpg scan_box=2029,195,2181,330 size=700x622
2026-12-02 19:31:03 UTC  CROP  P03 P03_c02.jpg scan_box=1640,516,1881,633 size=700x340
2026-12-02 19:31:57 UTC  READINGS  places=19 letters=36 seen_sha256=c622dd31876ead973c7c67e75031d976a008164cba4f5281cc6aa07e64194e97
2026-12-02 19:33:06 UTC  CROP  P18 P18_c02.jpg scan_box=1741,1074,1978,1185 size=700x328 on=G03
2026-12-02 19:33:07 UTC  CROP  P13 P13_c03.jpg scan_box=955,1083,1719,1349 size=700x244 on=G03
2026-12-02 19:36:17 UTC  APPLY  places=19 changed=10 page_sha256=cf74b973c9db216264fd5acb897408a805afbe3c8ddbda33c4ab616df360ca64 answers_sha256=be06301818767c32c930fcc173dff672917df608efc9825503360d055d04aa38 unknown_commands=0
2026-12-02 19:36:18 UTC  DONE  all conditions hold
```
