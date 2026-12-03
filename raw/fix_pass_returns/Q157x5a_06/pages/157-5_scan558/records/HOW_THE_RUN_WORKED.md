# How the run worked: Q157x5a_06_157-5_558

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_06_157-5_558

Page: cote 157-5, scan 558. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 15 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:22 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=17
2026-12-03 15:42:34 UTC  CROP  P01 P01_c01.jpg scan_box=231,116,340,202 size=700x552
2026-12-03 15:42:34 UTC  CROP  P02 P02_c01.jpg scan_box=606,205,746,283 size=700x390
2026-12-03 15:42:34 UTC  CROP  P03 P03_c01.jpg scan_box=1152,190,1260,296 size=700x687
2026-12-03 15:42:35 UTC  CROP  P05 P05_c01.jpg scan_box=706,577,1043,669 size=700x191
2026-12-03 15:42:35 UTC  CROP  P06 P06_c01.jpg scan_box=816,812,964,935 size=700x582
2026-12-03 15:42:35 UTC  CROP  P07 P07_c01.jpg scan_box=358,970,487,1093 size=700x667
2026-12-03 15:42:36 UTC  CROP  P07 P07_c02.jpg scan_box=1329,1733,1458,1838 size=700x570 on=G04
2026-12-03 15:42:36 UTC  CROP  P08 P08_c01.jpg scan_box=991,1311,1392,1456 size=700x253
2026-12-03 15:42:36 UTC  CROP  P14 P14_c01.jpg scan_box=980,2127,1302,2220 size=700x202
2026-12-03 15:42:36 UTC  CROP  P15 P15_c01.jpg scan_box=1425,2103,1668,2229 size=700x363
2026-12-03 15:42:37 UTC  CROP  P16 P16_c01.jpg scan_box=405,2252,578,2332 size=700x324
2026-12-03 15:42:37 UTC  CROP  P17 P17_c01.jpg scan_box=875,2234,974,2314 size=700x566
2026-12-03 15:44:29 UTC  READINGS  places=11 letters=11 seen_sha256=21b499e501b743184ff1d41464d9ba458cbb8480d8bd066118cce4510deb0aec
2026-12-03 15:45:51 UTC  CROP  P06 P06_c02.jpg scan_box=923,807,1191,931 size=700x324
2026-12-03 15:45:51 UTC  CROP  X01 X01_c01.jpg scan_box=1336,1740,1461,1837 size=700x543 on=G04
2026-12-03 15:45:52 UTC  CROP  X02 X02_c01.jpg scan_box=401,108,617,200 size=700x298 on=G01
2026-12-03 15:45:52 UTC  CROP  X03 X03_c01.jpg scan_box=1030,1212,1148,1321 size=700x647 on=G03
2026-12-03 15:47:44 UTC  CROP  X04 X04_c01.jpg scan_box=1050,388,1152,465 size=700x528 on=G02
2026-12-03 15:47:44 UTC  CROP  X05 X05_c01.jpg scan_box=1459,887,1671,996 size=700x360 on=G03
2026-12-03 15:47:44 UTC  CROP  X06 X06_c01.jpg scan_box=1272,1075,1663,1219 size=700x258 on=G03
2026-12-03 15:47:45 UTC  CROP  X07 X07_c01.jpg scan_box=870,1436,994,1542 size=700x598 on=G03
2026-12-03 15:47:45 UTC  CROP  X08 X08_c01.jpg scan_box=1111,1416,1245,1529 size=700x590 on=G03
2026-12-03 15:47:45 UTC  CROP  X09 X09_c01.jpg scan_box=238,1602,529,1705 size=700x248 on=G04
2026-12-03 15:47:45 UTC  CROP  X10 X10_c01.jpg scan_box=846,1532,1282,1658 size=700x202 on=G04
2026-12-03 15:47:46 UTC  CROP  X11 X11_c01.jpg scan_box=1394,1620,1526,1707 size=700x461 on=G04
2026-12-03 15:47:46 UTC  CROP  X12 X12_c01.jpg scan_box=574,1943,1097,2038 size=700x127 on=G05
2026-12-03 15:47:46 UTC  CROP  X13 X13_c01.jpg scan_box=351,2093,490,2185 size=700x463 on=G05
2026-12-03 15:47:47 UTC  CROP  X14 X14_c01.jpg scan_box=694,2161,804,2245 size=700x535 on=G05
2026-12-03 15:49:49 UTC  APPLY  places=11 changed=23 page_sha256=6a501a5194220104b103b3731f940aa1eb3fa8f56eaa965695a1248e54185ba0 answers_sha256=58b0455cd24a8653975ff8857f5f9383d3efdd3493382630e249b989d61cca7a unknown_commands=0
2026-12-03 15:49:50 UTC  DONE  all conditions hold
2026-12-03 15:55:51 UTC  DONE  all conditions hold
```
