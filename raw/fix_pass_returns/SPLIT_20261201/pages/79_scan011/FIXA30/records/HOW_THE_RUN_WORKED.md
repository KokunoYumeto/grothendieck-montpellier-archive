# How the run worked: FIXA30_79_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA30_79_011

Page: cote 79, scan 11. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:28:16 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=17
2026-12-01 15:28:51 UTC  CROP  P01 P01_c01.jpg scan_box=541,151,798,265 size=700x311
2026-12-01 15:28:51 UTC  CROP  P01 P01_c02.jpg scan_box=824,156,1036,256 size=700x330
2026-12-01 15:28:51 UTC  CROP  P03 P03_c01.jpg scan_box=822,262,1088,363 size=700x266
2026-12-01 15:28:51 UTC  CROP  P04 P04_c01.jpg scan_box=895,361,1023,453 size=700x503
2026-12-01 15:28:52 UTC  CROP  P05 P05_c01.jpg scan_box=395,599,645,714 size=700x322
2026-12-01 15:28:52 UTC  CROP  P05 P05_c02.jpg scan_box=638,577,956,705 size=700x282
2026-12-01 15:28:52 UTC  CROP  P05 P05_c03.jpg scan_box=961,528,1179,667 size=700x446
2026-12-01 15:28:52 UTC  CROP  P06 P06_c01.jpg scan_box=572,773,736,891 size=700x504
2026-12-01 15:28:52 UTC  CROP  P07 P07_c01.jpg scan_box=961,784,1126,889 size=700x445
2026-12-01 15:28:52 UTC  CROP  P08 P08_c01.jpg scan_box=784,907,954,1033 size=700x519
2026-12-01 15:28:52 UTC  CROP  P09 P09_c01.jpg scan_box=256,1077,383,1185 size=700x595
2026-12-01 15:28:52 UTC  CROP  P10 P10_c01.jpg scan_box=1118,1186,1332,1300 size=700x373
2026-12-01 15:28:52 UTC  CROP  P11 P11_c01.jpg scan_box=489,1340,983,1491 size=700x214
2026-12-01 15:28:52 UTC  CROP  P12 P12_c01.jpg scan_box=1046,1298,1358,1445 size=700x330
2026-12-01 15:28:52 UTC  CROP  P13 P13_c01.jpg scan_box=1048,1557,1385,1672 size=700x239
2026-12-01 15:28:52 UTC  CROP  P14 P14_c01.jpg scan_box=1407,1540,1658,1659 size=700x332
2026-12-01 15:29:00 UTC  CROP  P15 P15_c01.jpg scan_box=600,1712,981,1856 size=700x265
2026-12-01 15:29:00 UTC  CROP  P16 P16_c01.jpg scan_box=1008,1687,1380,1835 size=700x278
2026-12-01 15:29:00 UTC  CROP  P18 P18_c01.jpg scan_box=930,1947,1080,2058 size=700x518
2026-12-01 15:29:00 UTC  CROP  P19 P19_c01.jpg scan_box=1277,2043,1404,2159 size=700x639
2026-12-01 15:29:00 UTC  CROP  P20 P20_c01.jpg scan_box=17,746,310,1030 size=700x678 on=G02
2026-12-01 15:29:00 UTC  CROP  P20 P20_c02.jpg scan_box=10,888,329,1294 size=550x700 on=G02
2026-12-01 15:29:00 UTC  CROP  P20 P20_c03.jpg scan_box=204,555,524,960 size=553x700 on=G02
2026-12-01 15:29:13 UTC  CROP  P20 P20_c04.jpg scan_box=9,533,514,1284 size=471x700 on=G02
2026-12-01 15:29:13 UTC  CROP  P12 P12_c02.jpg scan_box=1265,1295,1349,1430 size=436x700
2026-12-01 15:29:13 UTC  CROP  P16 P16_c02.jpg scan_box=1023,1702,1142,1829 size=656x700
2026-12-01 15:29:13 UTC  CROP  P18 P18_c02.jpg scan_box=936,1961,1008,2044 size=607x700
2026-12-01 15:29:57 UTC  CROP  P20 P20_c05.jpg scan_box=241,594,570,911 size=700x674 on=G02
2026-12-01 15:29:57 UTC  CROP  P05 P05_c04.jpg scan_box=244,596,383,696 size=700x504 on=G02
2026-12-01 15:29:57 UTC  CROP  P01 P01_c03.jpg scan_box=647,157,740,258 size=645x700 on=G01
2026-12-01 15:30:43 UTC  READINGS  places=18 letters=22 seen_sha256=62457c97b9e81308e9765505c9bd10d7abee8847ea58bd84efb59bc8d9354169
2026-12-01 15:31:05 UTC  CROP  P20 P20_c06.jpg scan_box=374,627,519,801 size=583x700 on=G02
2026-12-01 15:31:05 UTC  CROP  P20 P20_c07.jpg scan_box=29,930,237,1207 size=526x700 on=G02
2026-12-01 15:31:06 UTC  CROP  P06 P06_c02.jpg scan_box=287,691,614,934 size=700x520 on=G02
2026-12-01 15:32:02 UTC  APPLY  places=18 changed=6 page_sha256=68b9108a93fc8cc5ff3a39ae6016b3b0da94e8ea3d6b913558b1c5dffaf3ea2a answers_sha256=fb37025241adebb01d58d6a5bd4513127843ec4ef84506ad7bf66fcaa795e5d7 unknown_commands=0
2026-12-01 15:32:31 UTC  DONE  all conditions hold
2026-12-01 15:39:47 UTC  DONE  all conditions hold
```
