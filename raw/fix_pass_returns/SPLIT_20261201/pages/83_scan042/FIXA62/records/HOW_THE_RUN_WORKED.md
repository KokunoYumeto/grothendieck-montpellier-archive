# How the run worked: FIXA62_83_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA62_83_042

Page: cote 83, scan 42. Written by tools/done.py from out/progress.log, 2026-12-01 15:55:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:04:02 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=0
2026-12-01 11:06:35 UTC  CROP  P01 P01_c01.jpg scan_box=429,114,572,185 size=700x348
2026-12-01 11:06:37 UTC  CROP  P01 P01_c02.jpg scan_box=559,117,717,191 size=700x328
2026-12-01 11:06:38 UTC  CROP  P01 P01_c03.jpg scan_box=792,29,943,179 size=700x695
2026-12-01 11:06:39 UTC  CROP  P01 P01_c04.jpg scan_box=940,87,1151,190 size=700x342
2026-12-01 11:06:40 UTC  CROP  P02 P02_c01.jpg scan_box=348,217,678,311 size=700x199
2026-12-01 11:06:42 UTC  CROP  P02 P02_c02.jpg scan_box=386,312,820,403 size=700x147
2026-12-01 11:06:43 UTC  CROP  P02 P02_c03.jpg scan_box=826,320,1069,404 size=700x242
2026-12-01 11:06:45 UTC  CROP  P02 P02_c04.jpg scan_box=1061,333,1356,409 size=700x180
2026-12-01 11:06:46 UTC  CROP  P03 P03_c01.jpg scan_box=282,446,383,558 size=631x700 on=page.jpg
2026-12-01 11:06:48 UTC  CROP  P04 P04_c01.jpg scan_box=433,578,651,672 size=700x302
2026-12-01 11:06:49 UTC  CROP  P06 P06_c01.jpg scan_box=857,793,1079,890 size=700x306
2026-12-01 11:06:51 UTC  CROP  P07 P07_c01.jpg scan_box=548,957,689,1045 size=700x437
2026-12-01 11:06:52 UTC  CROP  P08 P08_c01.jpg scan_box=974,945,1220,1048 size=700x293
2026-12-01 11:06:53 UTC  CROP  P09 P09_c01.jpg scan_box=1382,938,1671,1045 size=700x259
2026-12-01 11:06:54 UTC  CROP  P11 P11_c01.jpg scan_box=269,1313,578,1443 size=700x294
2026-12-01 11:06:55 UTC  CROP  P13 P13_c01.jpg scan_box=287,1916,708,2046 size=700x216
2026-12-01 11:06:56 UTC  CROP  P15 P15_c01.jpg scan_box=1271,67,1658,331 size=700x478 on=page.jpg
2026-12-01 11:07:59 UTC  CROP  P12 P12_c01.jpg scan_box=759,1517,886,1594 size=700x424
2026-12-01 11:08:00 UTC  CROP  P05 P05_c01.jpg scan_box=1139,578,1430,659 size=700x195
2026-12-01 11:08:07 UTC  CROP  P03 P03_c02.jpg scan_box=825,310,1071,411 size=700x287
2026-12-01 11:08:11 UTC  CROP  P08 P08_c02.jpg scan_box=983,940,1222,1048 size=700x316
2026-12-01 11:08:11 UTC  CROP  P01 P01_c05.jpg scan_box=147,67,299,223 size=682x700 on=page.jpg
2026-12-01 11:08:12 UTC  CROP  P03 P03_c03.jpg scan_box=183,295,315,427 size=700x700 on=page.jpg
2026-12-01 11:08:56 UTC  READINGS  places=15 letters=24 seen_sha256=e839386223bff2ca8ab1a9db441ad0790e0d6ff275b28d9828173b1461c94c54
2026-12-01 11:10:10 UTC  CROP  P13 P13_c02.jpg scan_box=557,1895,718,2023 size=700x557
2026-12-01 11:10:10 UTC  CROP  P15 P15_c02.jpg scan_box=1279,143,1539,255 size=700x302 on=page.jpg
2026-12-01 11:10:11 UTC  CROP  P03 P03_c04.jpg scan_box=379,302,826,407 size=700x164
2026-12-01 15:06:09 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=10
2026-12-01 15:06:09 UTC  READINGS  places=10 letters=15 seen_sha256=d2568f3dd84aa6c13643b37fc95df96e1b0afa18580b64f4d11ddad8eb32209d
2026-12-01 15:07:50 UTC  APPLY  places=10 changed=4 page_sha256=9663c2fca46eed16220de223aca0e21deb88dcb90680da8cafcb95f2ef6c450a answers_sha256=45ce9ada40f500e5fe1d5637c3c2dab693685ba939c391d186680c7295b314e1 unknown_commands=0
2026-12-01 15:07:52 UTC  DONE  all conditions hold
2026-12-01 15:55:11 UTC  DONE  all conditions hold
```
