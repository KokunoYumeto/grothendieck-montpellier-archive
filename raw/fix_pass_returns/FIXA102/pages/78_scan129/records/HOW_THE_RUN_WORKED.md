# How the run worked: FIXA102_78_129

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA102_78_129

Page: cote 78, scan 129. Written by tools/done.py from out/progress.log, 2026-12-01 11:28:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 11:17:16 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=0
2026-12-01 11:18:05 UTC  CROP  P01 P01_c01.jpg scan_box=132,85,320,199 size=700x424
2026-12-01 11:18:05 UTC  CROP  P01 P01_c02.jpg scan_box=326,78,533,207 size=700x436
2026-12-01 11:18:05 UTC  CROP  P01 P01_c03.jpg scan_box=55,235,258,322 size=700x300
2026-12-01 11:18:05 UTC  CROP  P01 P01_c04.jpg scan_box=611,91,1051,231 size=700x223 on=page.jpg
2026-12-01 11:18:23 UTC  CROP  P01 P01_c05.jpg scan_box=46,98,110,189 size=492x700
2026-12-01 11:18:23 UTC  CROP  P01 P01_c06.jpg scan_box=831,191,1219,319 size=700x231 on=page.jpg
2026-12-01 11:18:23 UTC  CROP  P02 P02_c01.jpg scan_box=155,367,627,511 size=700x214 on=page.jpg
2026-12-01 11:18:23 UTC  CROP  P02 P02_c02.jpg scan_box=167,486,595,590 size=700x170 on=page.jpg
2026-12-01 11:18:23 UTC  CROP  P03 P03_c01.jpg scan_box=212,817,361,1037 size=474x700
2026-12-01 11:18:23 UTC  CROP  P03 P03_c02.jpg scan_box=1017,795,1413,915 size=700x212
2026-12-01 11:18:39 UTC  CROP  P03 P03_c03.jpg scan_box=183,615,308,806 size=458x700 on=G02
2026-12-01 11:18:39 UTC  CROP  P03 P03_c04.jpg scan_box=874,601,1219,707 size=700x215 on=G02
2026-12-01 11:18:39 UTC  CROP  P04 P04_c01.jpg scan_box=219,859,663,979 size=700x189
2026-12-01 11:18:39 UTC  CROP  P04 P04_c02.jpg scan_box=660,855,892,945 size=700x272
2026-12-01 11:18:39 UTC  CROP  P05 P05_c01.jpg scan_box=467,965,899,1132 size=700x271
2026-12-01 11:18:39 UTC  CROP  P06 P06_c01.jpg scan_box=954,795,1214,907 size=700x302
2026-12-01 11:18:53 UTC  CROP  P06 P06_c02.jpg scan_box=954,901,1441,988 size=700x125
2026-12-01 11:18:53 UTC  CROP  P06 P06_c03.jpg scan_box=988,1029,1393,1150 size=700x209
2026-12-01 11:18:53 UTC  CROP  P07 P07_c01.jpg scan_box=211,1218,478,1335 size=700x307
2026-12-01 11:18:53 UTC  CROP  P07 P07_c02.jpg scan_box=599,1345,996,1446 size=700x178
2026-12-01 11:18:53 UTC  CROP  P07 P07_c03.jpg scan_box=930,1420,1394,1548 size=700x193 on=page.jpg
2026-12-01 11:18:53 UTC  CROP  P08 P08_c01.jpg scan_box=120,1534,432,1613 size=700x177
2026-12-01 11:19:14 UTC  CROP  P08 P08_c02.jpg scan_box=675,1545,1151,1630 size=700x125
2026-12-01 11:19:14 UTC  CROP  P08 P08_c03.jpg scan_box=72,1625,531,1767 size=700x217
2026-12-01 11:19:14 UTC  CROP  P08 P08_c04.jpg scan_box=706,1626,1159,1767 size=700x218
2026-12-01 11:19:14 UTC  CROP  P09 P09_c01.jpg scan_box=1184,1483,1592,1619 size=700x233
2026-12-01 11:19:14 UTC  CROP  P09 P09_c02.jpg scan_box=1204,1630,1638,1758 size=700x206
2026-12-01 11:19:14 UTC  CROP  P09 P09_c03.jpg scan_box=1206,1751,1363,1878 size=700x566
2026-12-01 11:19:30 UTC  CROP  P10 P10_c01.jpg scan_box=198,1778,466,1929 size=700x394 on=G05
2026-12-01 11:19:31 UTC  CROP  P10 P10_c02.jpg scan_box=656,1774,1124,1868 size=700x141 on=G05
2026-12-01 11:19:31 UTC  CROP  P10 P10_c03.jpg scan_box=1354,1805,1606,1890 size=700x236 on=G04
2026-12-01 11:19:31 UTC  CROP  P11 P11_c01.jpg scan_box=35,1925,184,2017 size=700x432
2026-12-01 11:19:31 UTC  CROP  P11 P11_c02.jpg scan_box=949,1893,1270,1981 size=700x192
2026-12-01 11:19:31 UTC  CROP  P12 P12_c01.jpg scan_box=433,1970,982,2063 size=700x119
2026-12-01 11:19:47 UTC  CROP  P12 P12_c02.jpg scan_box=995,1955,1565,2102 size=700x181 on=G06
2026-12-01 11:19:48 UTC  CROP  P13 P13_c01.jpg scan_box=44,2125,984,2182 size=700x42 on=G06
2026-12-01 11:19:48 UTC  CROP  P14 P14_c01.jpg scan_box=216,2183,793,2286 size=700x125
2026-12-01 11:19:48 UTC  CROP  P14 P14_c02.jpg scan_box=870,2166,1550,2326 size=700x165 on=page.jpg
2026-12-01 11:19:48 UTC  CROP  P14 P14_c03.jpg scan_box=327,2222,835,2330 size=700x149 on=page.jpg
2026-12-01 11:19:48 UTC  CROP  P07 P07_c04.jpg scan_box=1102,1324,1438,1432 size=700x225 on=page.jpg
2026-12-01 11:20:08 UTC  CROP  P13 P13_c02.jpg scan_box=44,2123,276,2199 size=700x229
2026-12-01 11:20:08 UTC  CROP  P14 P14_c04.jpg scan_box=1130,2254,1666,2350 size=700x125 on=page.jpg
2026-12-01 11:20:58 UTC  READINGS  places=14 letters=27 seen_sha256=fad222e223fc3ec18bdddb3fa2b04330bbc5f90ed34864d980126e60a20f3d2b
2026-12-01 11:22:42 UTC  APPLY  places=14 changed=7 page_sha256=fde50515747121ad4b1d544c547629e7761ffab516d68799e302323bc3aa61cd answers_sha256=ddfaf88d5b4d10b49025c7d34e594517500640dc762c1415c2342465a3835024 unknown_commands=0
2026-12-01 11:23:18 UTC  DONE  all conditions hold
2026-12-01 11:28:56 UTC  DONE  all conditions hold
```
