# How the run worked: Q132_04_132_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_04_132_021

Page: cote 132, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 23 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:32 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=37
2026-12-02 08:51:34 UTC  CROP  P01 P01_c01.jpg scan_box=763,104,980,205 size=700x326
2026-12-02 08:51:34 UTC  CROP  P02 P02_c01.jpg scan_box=1246,132,1335,202 size=700x551
2026-12-02 08:51:34 UTC  CROP  P03 P03_c01.jpg scan_box=1421,132,1502,206 size=700x640
2026-12-02 08:51:34 UTC  CROP  P04 P04_c01.jpg scan_box=404,195,493,256 size=700x480
2026-12-02 08:51:34 UTC  CROP  P05 P05_c01.jpg scan_box=756,188,860,262 size=700x498
2026-12-02 08:51:35 UTC  CROP  P06 P06_c01.jpg scan_box=489,288,588,363 size=700x530
2026-12-02 08:51:35 UTC  CROP  P08 P08_c01.jpg scan_box=558,366,643,415 size=700x404
2026-12-02 08:51:35 UTC  CROP  P09 P09_c01.jpg scan_box=1004,346,1119,420 size=700x450
2026-12-02 08:51:35 UTC  CROP  P11 P11_c01.jpg scan_box=979,435,1059,491 size=700x490
2026-12-02 08:51:35 UTC  CROP  P12 P12_c01.jpg scan_box=1096,426,1184,487 size=700x485
2026-12-02 08:51:35 UTC  CROP  P13 P13_c01.jpg scan_box=923,501,1203,553 size=700x130
2026-12-02 08:51:35 UTC  CROP  P14 P14_c01.jpg scan_box=1245,470,1333,552 size=700x652
2026-12-02 08:51:36 UTC  CROP  P15 P15_c01.jpg scan_box=1354,565,1433,612 size=700x416
2026-12-02 08:51:36 UTC  CROP  P16 P16_c01.jpg scan_box=1430,555,1518,608 size=700x422
2026-12-02 08:51:36 UTC  CROP  P17 P17_c01.jpg scan_box=484,677,576,735 size=700x441
2026-12-02 08:51:36 UTC  CROP  P18 P18_c01.jpg scan_box=780,665,867,728 size=700x507
2026-12-02 08:51:36 UTC  CROP  P19 P19_c01.jpg scan_box=935,682,1104,743 size=700x253
2026-12-02 08:51:36 UTC  CROP  P20 P20_c01.jpg scan_box=1098,718,1179,778 size=700x519
2026-12-02 08:51:36 UTC  CROP  P22 P22_c01.jpg scan_box=608,923,721,976 size=700x328
2026-12-02 08:51:37 UTC  CROP  P23 P23_c01.jpg scan_box=1269,889,1514,950 size=700x174
2026-12-02 08:51:37 UTC  CROP  P24 P24_c01.jpg scan_box=598,1079,693,1137 size=700x427
2026-12-02 08:51:37 UTC  CROP  P25 P25_c01.jpg scan_box=812,1143,1226,1352 size=700x353
2026-12-02 08:51:37 UTC  CROP  P26 P26_c01.jpg scan_box=670,1336,876,1472 size=700x462
2026-12-02 08:51:37 UTC  CROP  P27 P27_c01.jpg scan_box=495,1547,804,1636 size=700x202
2026-12-02 08:51:37 UTC  CROP  P28 P28_c01.jpg scan_box=554,1605,1038,1709 size=700x150
2026-12-02 08:51:37 UTC  CROP  P29 P29_c01.jpg scan_box=838,1689,1051,1746 size=700x187
2026-12-02 08:51:38 UTC  CROP  P31 P31_c01.jpg scan_box=502,1878,1121,1959 size=700x92
2026-12-02 08:51:38 UTC  CROP  P35 P35_c01.jpg scan_box=901,2132,995,2186 size=700x402
2026-12-02 08:51:38 UTC  CROP  P37 P37_c01.jpg scan_box=1515,2264,1671,2344 size=700x359 on=page.jpg
2026-12-02 08:51:38 UTC  CROP  P38 P38_c01.jpg scan_box=1113,1325,1635,1458 size=700x178 on=G04
2026-12-02 08:51:38 UTC  CROP  P39 P39_c01.jpg scan_box=1513,1325,1630,1386 size=700x365 on=G04
2026-12-02 08:52:30 UTC  CROP  P35 P35_c02.jpg scan_box=709,2126,811,2177 size=700x350 on=G06
2026-12-02 08:52:30 UTC  CROP  P15 P15_c02.jpg scan_box=788,366,876,422 size=700x445 on=G01
2026-12-02 08:53:13 UTC  READINGS  places=34 letters=66 seen_sha256=38b6e24a68dac396bdf04ac52862cd2ddee35dd9bf3960e0386eea5b9b71c4a2
2026-12-02 08:54:08 UTC  CROP  P38 P38_c02.jpg scan_box=245,1203,291,1264 size=528x700 on=G03
2026-12-02 08:54:08 UTC  CROP  P39 P39_c02.jpg scan_box=1366,1343,1477,1400 size=700x359 on=G04
2026-12-02 08:54:08 UTC  CROP  P29 P29_c02.jpg scan_box=564,1687,656,1763 size=700x578
2026-12-02 08:54:09 UTC  CROP  X01 X01_c01.jpg scan_box=879,569,986,620 size=700x334 on=G02
2026-12-02 08:54:09 UTC  CROP  X02 X02_c01.jpg scan_box=1280,699,1393,782 size=700x514 on=G02
2026-12-02 08:54:09 UTC  CROP  P32 P32_c01.jpg scan_box=904,1967,1110,2048 size=700x275
2026-12-02 08:57:02 UTC  APPLY  places=34 changed=21 page_sha256=cc4dbfac4fbb29715f43edf79690af7de6c5466302fc032a7df954f38256c737 answers_sha256=2bc2aee2740d5b8d3df2c6bdb68a08aa8d144c7e0e5df1e58ee9fb70616a265c unknown_commands=0
2026-12-02 08:57:02 UTC  DONE  all conditions hold
2026-12-02 09:19:53 UTC  DONE  all conditions hold
```
