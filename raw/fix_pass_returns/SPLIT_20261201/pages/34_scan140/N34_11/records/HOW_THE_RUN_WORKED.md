# How the run worked: N34_11_34_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_11_34_140

Page: cote 34, scan 140. Written by tools/done.py from out/progress.log, 2026-12-01 18:14:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:05:43 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=15
2026-12-01 18:07:10 UTC  CROP  P03 P03_c01.jpg scan_box=1304,188,1570,313 size=700x329
2026-12-01 18:07:10 UTC  CROP  P05 P05_c01.jpg scan_box=595,324,684,403 size=700x621
2026-12-01 18:07:11 UTC  CROP  P07 P07_c01.jpg scan_box=875,393,1091,464 size=700x230
2026-12-01 18:07:11 UTC  CROP  P07 P07_c02.jpg scan_box=619,465,1273,565 size=700x107
2026-12-01 18:07:11 UTC  CROP  P08 P08_c01.jpg scan_box=687,570,952,632 size=700x164
2026-12-01 18:07:11 UTC  CROP  P09 P09_c01.jpg scan_box=658,618,1329,703 size=700x89
2026-12-01 18:07:11 UTC  CROP  P09 P09_c02.jpg scan_box=826,691,1054,752 size=700x187
2026-12-01 18:07:11 UTC  CROP  P10 P10_c01.jpg scan_box=549,719,638,800 size=700x637
2026-12-01 18:07:12 UTC  CROP  P11 P11_c01.jpg scan_box=1264,726,1341,798 size=700x655
2026-12-01 18:07:12 UTC  CROP  P13 P13_c01.jpg scan_box=914,821,988,893 size=700x681
2026-12-01 18:07:12 UTC  CROP  P15 P15_c01.jpg scan_box=989,917,1097,999 size=700x531
2026-12-01 18:07:12 UTC  CROP  P17 P17_c01.jpg scan_box=1178,902,1582,1009 size=700x185 on=G02
2026-12-01 18:07:12 UTC  CROP  P19 P19_c01.jpg scan_box=311,1126,472,1195 size=700x300
2026-12-01 18:07:12 UTC  CROP  P23 P23_c01.jpg scan_box=616,1393,1090,1465 size=700x106
2026-12-01 18:07:13 UTC  CROP  P23 P23_c02.jpg scan_box=1263,1389,1658,1472 size=700x147
2026-12-01 18:07:13 UTC  CROP  P24 P24_c01.jpg scan_box=588,1626,1090,1719 size=700x130
2026-12-01 18:07:13 UTC  CROP  P24 P24_c02.jpg scan_box=604,1733,1115,1860 size=700x174
2026-12-01 18:07:13 UTC  CROP  P24 P24_c03.jpg scan_box=787,1728,911,1810 size=700x463
2026-12-01 18:07:13 UTC  CROP  P29 P29_c01.jpg scan_box=34,751,294,965 size=700x576 on=G02
2026-12-01 18:07:14 UTC  CROP  P29 P29_c02.jpg scan_box=92,753,261,819 size=700x273 on=G02
2026-12-01 18:08:32 UTC  READINGS  places=14 letters=28 seen_sha256=43520571293e1a58e40946d638e5d1305ea728d661ddf8c1ac2d0289fc9b11f2
2026-12-01 18:09:51 UTC  CROP  P24 P24_c04.jpg scan_box=985,1770,1057,1847 size=655x700
2026-12-01 18:12:09 UTC  APPLY  places=14 changed=6 page_sha256=96509d9288a9b378877d5752056bfe413bbbdb4580e2677fbb5942409320d613 answers_sha256=a496ef4010bed9e0f95bf50c1ec1b57b47c9d17f7ac8160aef093c8b9c4b59a2 unknown_commands=0
2026-12-01 18:12:09 UTC  DONE  all conditions hold
2026-12-01 18:13:36 UTC  READINGS  places=14 letters=28 seen_sha256=ce628c0d1b62ba12f70e880202b8bcdea1a436cf3449c3ce14f7b8a825678cc2
2026-12-01 18:13:36 UTC  APPLY  places=14 changed=6 page_sha256=96509d9288a9b378877d5752056bfe413bbbdb4580e2677fbb5942409320d613 answers_sha256=a496ef4010bed9e0f95bf50c1ec1b57b47c9d17f7ac8160aef093c8b9c4b59a2 unknown_commands=0
2026-12-01 18:13:36 UTC  DONE  all conditions hold
2026-12-01 18:14:28 UTC  DONE  all conditions hold
```
