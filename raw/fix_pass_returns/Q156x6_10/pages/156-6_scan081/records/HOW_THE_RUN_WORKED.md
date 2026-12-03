# How the run worked: Q156x6_10_156-6_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_10_156-6_081

Page: cote 156-6, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 12:35:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 15 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 7 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 23 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: P34 (none (G05 x0.97)).

## The log

```
2026-12-03 12:28:26 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=34
2026-12-03 12:29:40 UTC  CROP  P03 P03_c01.jpg scan_box=255,282,356,358 size=700x527
2026-12-03 12:29:40 UTC  CROP  P06 P06_c01.jpg scan_box=969,326,1485,403 size=700x104
2026-12-03 12:29:40 UTC  CROP  P07 P07_c01.jpg scan_box=1419,296,1661,382 size=700x249
2026-12-03 12:29:40 UTC  CROP  P09 P09_c01.jpg scan_box=461,543,542,621 size=700x674
2026-12-03 12:29:41 UTC  CROP  P10 P10_c01.jpg scan_box=1108,517,1296,607 size=700x335
2026-12-03 12:29:41 UTC  CROP  P11 P11_c01.jpg scan_box=1367,506,1541,604 size=700x394 on=G01
2026-12-03 12:29:41 UTC  CROP  P14 P14_c01.jpg scan_box=1117,700,1517,784 size=700x147
2026-12-03 12:29:41 UTC  CROP  P15 P15_c01.jpg scan_box=1184,796,1484,876 size=700x187
2026-12-03 12:29:41 UTC  CROP  P16 P16_c01.jpg scan_box=377,930,637,1006 size=700x205
2026-12-03 12:29:41 UTC  CROP  P18 P18_c01.jpg scan_box=274,1290,390,1374 size=700x507
2026-12-03 12:29:42 UTC  CROP  P20 P20_c01.jpg scan_box=953,1370,1373,1454 size=700x140
2026-12-03 12:29:42 UTC  CROP  P21 P21_c01.jpg scan_box=577,1553,778,1626 size=700x254
2026-12-03 12:29:42 UTC  CROP  P23 P23_c01.jpg scan_box=612,1645,682,1705 size=700x600 on=G04
2026-12-03 12:29:42 UTC  CROP  P24 P24_c01.jpg scan_box=655,1714,841,1794 size=700x301
2026-12-03 12:29:42 UTC  CROP  P26 P26_c01.jpg scan_box=298,1959,708,2060 size=700x172
2026-12-03 12:29:42 UTC  CROP  P27 P27_c01.jpg scan_box=909,1956,1185,2027 size=700x180
2026-12-03 12:29:42 UTC  CROP  P29 P29_c01.jpg scan_box=1233,2022,1449,2102 size=700x259
2026-12-03 12:29:43 UTC  CROP  P30 P30_c01.jpg scan_box=308,2145,522,2227 size=700x268
2026-12-03 12:29:43 UTC  CROP  P31 P31_c01.jpg scan_box=536,2174,721,2251 size=700x291
2026-12-03 12:29:43 UTC  CROP  P32 P32_c01.jpg scan_box=1359,2163,1536,2250 size=700x344
2026-12-03 12:29:43 UTC  CROP  P32 P32_c02.jpg scan_box=320,2254,552,2333 size=700x238
2026-12-03 12:29:43 UTC  CROP  P33 P33_c01.jpg scan_box=780,2234,875,2303 size=700x508
2026-12-03 12:29:43 UTC  CROP  P35 P35_c01.jpg scan_box=1130,1066,1664,1291 size=700x295 on=G03
2026-12-03 12:29:43 UTC  CROP  P36 P36_c01.jpg scan_box=18,1211,254,1347 size=700x403 on=G03
2026-12-03 12:29:44 UTC  CROP  P37 P37_c01.jpg scan_box=24,1775,241,1896 size=700x390
2026-12-03 12:31:02 UTC  CROP  P38 P38_c01.jpg scan_box=11,1870,319,2341 size=458x700 on=page.jpg
2026-12-03 12:31:40 UTC  READINGS  places=27 letters=48 seen_sha256=4e8919faca3acaef152e56b2a77d2a080eac8a3334c81ca7445145a3b48ff5a9
2026-12-03 12:32:52 UTC  CROP  P14 P14_c02.jpg scan_box=267,826,609,918 size=700x188 on=G02
2026-12-03 12:32:52 UTC  CROP  P20 P20_c02.jpg scan_box=958,1363,1512,1450 size=700x110
2026-12-03 12:32:53 UTC  CROP  P35 P35_c02.jpg scan_box=18,1211,254,1347 size=700x403 on=G03
2026-12-03 12:32:53 UTC  CROP  P36 P36_c02.jpg scan_box=1237,1220,1658,1288 size=700x113 on=G03
2026-12-03 12:35:00 UTC  APPLY  places=27 changed=16 page_sha256=c821c736758b44652c7a32f0169a94b2485831985fcd2bac4cdad5f689a94f39 answers_sha256=c143926c0aa1077de01f66d346cfd841a0ee06106a0156acbb67ad5d3e7459d8 unknown_commands=0
2026-12-03 12:35:00 UTC  DONE  all conditions hold
```
