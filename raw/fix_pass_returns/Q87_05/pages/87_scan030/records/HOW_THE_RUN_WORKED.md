# How the run worked: Q87_05_87_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_05_87_030

Page: cote 87, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:54 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=36
2026-12-02 09:09:41 UTC  CROP  P01 P01_c01.jpg scan_box=631,65,695,138 size=614x700
2026-12-02 09:09:41 UTC  CROP  P02 P02_c01.jpg scan_box=963,58,1096,176 size=700x621
2026-12-02 09:09:41 UTC  CROP  P03 P03_c01.jpg scan_box=1175,62,1452,149 size=700x220
2026-12-02 09:09:41 UTC  CROP  P04 P04_c01.jpg scan_box=704,160,1288,247 size=700x104
2026-12-02 09:09:41 UTC  CROP  P06 P06_c01.jpg scan_box=1186,248,1547,366 size=700x229
2026-12-02 09:09:42 UTC  CROP  P06 P06_c02.jpg scan_box=1436,351,1642,427 size=700x258
2026-12-02 09:09:42 UTC  CROP  P08 P08_c01.jpg scan_box=513,492,604,567 size=700x577
2026-12-02 09:09:42 UTC  CROP  P09 P09_c01.jpg scan_box=1427,505,1542,573 size=700x414
2026-12-02 09:09:42 UTC  CROP  P10 P10_c01.jpg scan_box=392,871,456,947 size=589x700
2026-12-02 09:09:42 UTC  CROP  P11 P11_c01.jpg scan_box=969,812,1539,906 size=700x115
2026-12-02 09:09:42 UTC  CROP  P12 P12_c01.jpg scan_box=547,975,669,1045 size=700x402
2026-12-02 09:09:43 UTC  CROP  P13 P13_c01.jpg scan_box=850,1053,1108,1148 size=700x258
2026-12-02 09:09:43 UTC  CROP  P15 P15_c01.jpg scan_box=484,1120,879,1213 size=700x165 on=G03
2026-12-02 09:09:43 UTC  CROP  P16 P16_c01.jpg scan_box=578,1220,731,1292 size=700x329
2026-12-02 09:09:43 UTC  CROP  P17 P17_c01.jpg scan_box=799,1221,984,1308 size=700x329
2026-12-02 09:09:43 UTC  CROP  P20 P20_c01.jpg scan_box=1065,1302,1325,1391 size=700x240
2026-12-02 09:09:43 UTC  CROP  P23 P23_c01.jpg scan_box=1117,1397,1224,1469 size=700x471
2026-12-02 09:09:43 UTC  CROP  P24 P24_c01.jpg scan_box=1398,1399,1470,1476 size=655x700
2026-12-02 09:09:44 UTC  CROP  P25 P25_c01.jpg scan_box=507,1498,589,1565 size=700x572
2026-12-02 09:09:44 UTC  CROP  P28 P28_c01.jpg scan_box=587,1606,716,1669 size=700x342
2026-12-02 09:09:44 UTC  CROP  P32 P32_c01.jpg scan_box=576,1740,1424,1968 size=700x188 on=page.jpg
2026-12-02 09:09:44 UTC  CROP  P33 P33_c01.jpg scan_box=1389,1964,1540,2047 size=700x385
2026-12-02 09:09:44 UTC  CROP  P34 P34_c01.jpg scan_box=1398,2150,1611,2226 size=700x250
2026-12-02 09:09:44 UTC  CROP  P35 P35_c01.jpg scan_box=1020,2224,1126,2288 size=700x423
2026-12-02 09:09:44 UTC  CROP  P36 P36_c01.jpg scan_box=1463,2214,1623,2285 size=700x311
2026-12-02 09:09:45 UTC  CROP  P37 P37_c01.jpg scan_box=216,1808,388,1984 size=684x700 on=page.jpg
2026-12-02 09:10:54 UTC  CROP  P09 P09_c02.jpg scan_box=1318,501,1439,572 size=700x411
2026-12-02 09:10:54 UTC  CROP  P27 P27_c01.jpg scan_box=1568,1493,1672,1583 size=700x606
2026-12-02 09:10:54 UTC  CROP  X01 X01_c01.jpg scan_box=1223,1659,1300,1738 size=682x700 on=G04
2026-12-02 09:11:52 UTC  READINGS  places=25 letters=48 seen_sha256=aa3554aa596276738a2ef0537c5dc1f8580687383da94259bb0cf157acb020f8
2026-12-02 09:20:23 UTC  APPLY  places=25 changed=10 page_sha256=ea109e3d34ca189fa885a9f22850edb008c43adb2dd86d2dce20292c8200a4ec answers_sha256=52f1d32397282da3a9b61dd09527bf5577c13a064d7cc9da511d21f8e7dc5baf unknown_commands=0
2026-12-02 09:20:23 UTC  DONE  all conditions hold
2026-12-02 09:21:00 UTC  DONE  all conditions hold
2026-12-02 09:24:31 UTC  DONE  all conditions hold
```
