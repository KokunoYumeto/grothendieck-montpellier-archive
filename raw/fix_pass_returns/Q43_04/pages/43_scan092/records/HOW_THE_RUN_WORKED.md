# How the run worked: Q43_04_43_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_04_43_092

Page: cote 43, scan 92. Written by tools/done.py from out/progress.log, 2026-12-02 09:30:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 16 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 12 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 26 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| changed, without a close-up | 3 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: P11 (none (G03 x0.90)), P20 (none (G04 x1.00)), P26 (none (G05 x1.00)).

## The log

```
2026-12-02 08:36:49 UTC  PLACES  places=29 pictures=7 his=0 placed_by_map=29
2026-12-02 08:38:42 UTC  CROP  P01 P01_c01.jpg scan_box=198,110,280,207 size=592x700
2026-12-02 08:38:42 UTC  CROP  P02 P02_c01.jpg scan_box=796,141,1192,218 size=700x136
2026-12-02 08:38:42 UTC  CROP  P03 P03_c01.jpg scan_box=591,218,1037,307 size=700x140
2026-12-02 08:38:43 UTC  CROP  P04 P04_c01.jpg scan_box=1168,239,1460,309 size=700x168
2026-12-02 08:38:43 UTC  CROP  P05 P05_c01.jpg scan_box=796,484,958,571 size=700x376
2026-12-02 08:38:43 UTC  CROP  P06 P06_c01.jpg scan_box=423,613,518,696 size=700x612
2026-12-02 08:38:43 UTC  CROP  P07 P07_c01.jpg scan_box=1251,729,1659,828 size=700x170
2026-12-02 08:38:43 UTC  CROP  P07 P07_c02.jpg scan_box=1005,686,1122,741 size=700x329
2026-12-02 08:38:44 UTC  CROP  P08 P08_c01.jpg scan_box=277,927,489,1002 size=700x248
2026-12-02 08:38:44 UTC  CROP  P09 P09_c01.jpg scan_box=1374,917,1623,990 size=700x205
2026-12-02 08:38:44 UTC  CROP  P10 P10_c01.jpg scan_box=710,990,1354,1059 size=700x75
2026-12-02 08:38:44 UTC  CROP  P12 P12_c01.jpg scan_box=1100,1048,1258,1112 size=700x284
2026-12-02 08:38:45 UTC  CROP  P14 P14_c01.jpg scan_box=455,1200,706,1282 size=700x229
2026-12-02 08:38:45 UTC  CROP  P17 P17_c01.jpg scan_box=556,1297,919,1349 size=700x100
2026-12-02 08:38:45 UTC  CROP  P18 P18_c01.jpg scan_box=499,1356,562,1417 size=700x678
2026-12-02 08:38:45 UTC  CROP  P19 P19_c01.jpg scan_box=1177,1326,1675,1402 size=700x107
2026-12-02 08:38:46 UTC  CROP  P21 P21_c01.jpg scan_box=745,1435,801,1483 size=700x600
2026-12-02 08:38:46 UTC  CROP  P22 P22_c01.jpg scan_box=415,1511,498,1552 size=700x346
2026-12-02 08:38:46 UTC  CROP  P24 P24_c01.jpg scan_box=1038,1474,1660,1542 size=700x77
2026-12-02 08:38:46 UTC  CROP  P25 P25_c01.jpg scan_box=1057,1660,1275,1780 size=700x385
2026-12-02 08:38:46 UTC  CROP  P27 P27_c01.jpg scan_box=1265,1802,1348,1846 size=700x371
2026-12-02 08:38:47 UTC  CROP  P28 P28_c01.jpg scan_box=539,1957,755,2026 size=700x224
2026-12-02 08:38:47 UTC  CROP  P30 P30_c01.jpg scan_box=660,2036,734,2085 size=700x464
2026-12-02 08:38:47 UTC  CROP  P32 P32_c01.jpg scan_box=164,565,255,628 size=700x485
2026-12-02 08:38:47 UTC  CROP  P33 P33_c01.jpg scan_box=30,627,171,724 size=700x482
2026-12-02 08:38:47 UTC  CROP  P34 P34_c01.jpg scan_box=20,766,415,1007 size=700x427
2026-12-02 08:38:48 UTC  CROP  P34 P34_c02.jpg scan_box=20,900,303,1084 size=700x455
2026-12-02 08:39:43 UTC  CROP  P34 P34_c03.jpg scan_box=20,970,317,1174 size=700x481
2026-12-02 08:39:43 UTC  CROP  P07 P07_c03.jpg scan_box=1420,741,1551,819 size=700x417
2026-12-02 08:40:11 UTC  CROP  P34 P34_c04.jpg scan_box=20,795,439,1019 size=700x374
2026-12-02 08:41:04 UTC  READINGS  places=29 letters=47 seen_sha256=a98b04ddcd16623dbe653108a3129a01c460277faad234c1458fe10ef47add38
2026-12-02 08:42:32 UTC  CROP  P02 P02_c02.jpg scan_box=1082,155,1189,217 size=700x406
2026-12-02 08:42:33 UTC  CROP  P24 P24_c02.jpg scan_box=884,1483,1228,1553 size=700x142
2026-12-02 08:44:00 UTC  CROP  X01 X01_c01.jpg scan_box=697,318,907,380 size=700x207 on=G01
2026-12-02 08:44:01 UTC  CROP  X02 X02_c01.jpg scan_box=981,1722,1151,1797 size=700x309 on=G05
2026-12-02 08:45:34 UTC  APPLY  places=29 changed=23 page_sha256=396f9ab9bf720cf28e5328849f4fdda244b3709902068ebaa0a1a124b820a4e8 answers_sha256=ec23d91dd685fa27427e6ee1e8d0f346b1c8f6c62638e84c8f3d7a3f72db5c18 unknown_commands=0
2026-12-02 08:45:35 UTC  DONE  all conditions hold
2026-12-02 09:30:46 UTC  DONE  all conditions hold
```
