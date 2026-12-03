# How the run worked: Q156x9_07_156-9_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_07_156-9_034

Page: cote 156-9, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 12:35:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 11 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 12 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:26:40 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=32
2026-12-03 12:27:28 UTC  CROP  P02 P02_c01.jpg scan_box=568,113,986,208 size=700x159
2026-12-03 12:27:28 UTC  CROP  P03 P03_c01.jpg scan_box=233,173,732,307 size=700x188
2026-12-03 12:27:29 UTC  CROP  P04 P04_c01.jpg scan_box=906,210,1624,316 size=700x103
2026-12-03 12:27:29 UTC  CROP  P07 P07_c01.jpg scan_box=384,486,1260,597 size=700x89
2026-12-03 12:27:29 UTC  CROP  P12 P12_c01.jpg scan_box=780,666,1012,740 size=700x223
2026-12-03 12:27:29 UTC  CROP  P13 P13_c01.jpg scan_box=727,752,1473,855 size=700x97
2026-12-03 12:27:29 UTC  CROP  P14 P14_c01.jpg scan_box=382,860,1016,971 size=700x123
2026-12-03 12:27:29 UTC  CROP  P15 P15_c01.jpg scan_box=414,958,1198,1047 size=700x79
2026-12-03 12:27:29 UTC  CROP  P17 P17_c01.jpg scan_box=1322,1083,1637,1203 size=700x267
2026-12-03 12:27:30 UTC  CROP  P18 P18_c01.jpg scan_box=1412,1105,1582,1192 size=700x358
2026-12-03 12:27:30 UTC  CROP  P19 P19_c01.jpg scan_box=1411,1116,1668,1193 size=700x210
2026-12-03 12:27:30 UTC  CROP  P20 P20_c01.jpg scan_box=320,1408,659,1486 size=700x161
2026-12-03 12:27:30 UTC  CROP  P21 P21_c01.jpg scan_box=360,1465,593,1558 size=700x279
2026-12-03 12:27:30 UTC  CROP  P22 P22_c01.jpg scan_box=1176,1445,1652,1584 size=700x204
2026-12-03 12:27:30 UTC  CROP  P23 P23_c01.jpg scan_box=305,1603,500,1711 size=700x388
2026-12-03 12:27:30 UTC  CROP  P24 P24_c01.jpg scan_box=480,1612,581,1700 size=700x610
2026-12-03 12:27:31 UTC  CROP  P25 P25_c01.jpg scan_box=337,1721,842,1815 size=700x130
2026-12-03 12:27:31 UTC  CROP  P26 P26_c01.jpg scan_box=333,1821,750,1918 size=700x163
2026-12-03 12:27:31 UTC  CROP  P30 P30_c01.jpg scan_box=814,1908,982,2012 size=700x433
2026-12-03 12:27:31 UTC  CROP  P31 P31_c01.jpg scan_box=1244,1874,1579,2017 size=700x299
2026-12-03 12:27:31 UTC  CROP  P32 P32_c01.jpg scan_box=16,2008,309,2121 size=700x270
2026-12-03 12:27:31 UTC  CROP  P32 P32_c02.jpg scan_box=321,2019,1144,2332 size=700x266
2026-12-03 12:27:32 UTC  CROP  P33 P33_c01.jpg scan_box=46,48,253,219 size=700x578 on=G01
2026-12-03 12:27:32 UTC  CROP  P34 P34_c01.jpg scan_box=3,458,518,849 size=700x531 on=page.jpg
2026-12-03 12:27:32 UTC  CROP  P35 P35_c01.jpg scan_box=3,981,467,1480 size=651x700 on=page.jpg
2026-12-03 12:27:32 UTC  CROP  P36 P36_c01.jpg scan_box=7,1288,558,1775 size=700x619 on=page.jpg
2026-12-03 12:27:32 UTC  CROP  P37 P37_c01.jpg scan_box=3,1535,582,2054 size=700x627 on=page.jpg
2026-12-03 12:28:53 UTC  CROP  P32 P32_c03.jpg scan_box=16,2032,467,2242 size=700x326
2026-12-03 12:28:53 UTC  CROP  P04 P04_c02.jpg scan_box=1389,222,1629,322 size=700x292
2026-12-03 12:28:53 UTC  CROP  P34 P34_c02.jpg scan_box=3,382,598,857 size=700x559 on=page.jpg
2026-12-03 12:28:53 UTC  CROP  X01 X01_c01.jpg scan_box=572,117,820,211 size=700x265 on=G01
2026-12-03 12:31:17 UTC  READINGS  places=26 letters=49 seen_sha256=17bb59801152aec631470b7559e1ae7be2a7cc0764916d6134c3d733b1e37676
2026-12-03 12:32:10 UTC  CROP  X02 X02_c01.jpg scan_box=1437,1941,1657,2048 size=700x340 on=G04
2026-12-03 12:35:55 UTC  APPLY  places=26 changed=20 page_sha256=8a1b120ff41f66ef8acd25815ca75f16e11989fda3c0ff2a68ec39dcd9d043d3 answers_sha256=c3ee5eafd20625772258c9c7ead4c38aed34fa16c5f7805beccf303af7c672ca unknown_commands=0
2026-12-03 12:35:55 UTC  DONE  all conditions hold
```
