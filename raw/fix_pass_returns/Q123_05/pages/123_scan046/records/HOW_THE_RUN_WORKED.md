# How the run worked: Q123_05_123_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_05_123_046

Page: cote 123, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 09:05:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 18 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:56:09 UTC  PLACES  places=30 pictures=5 his=3 placed_by_map=44
2026-12-03 08:57:30 UTC  CROP  P01 P01_c01.jpg scan_box=701,48,820,159 size=700x653
2026-12-03 08:57:30 UTC  CROP  P03 P03_c01.jpg scan_box=544,156,643,243 size=700x615
2026-12-03 08:57:30 UTC  CROP  P04 P04_c01.jpg scan_box=882,151,1111,294 size=700x437
2026-12-03 08:57:31 UTC  CROP  P04 P04_c02.jpg scan_box=1185,134,1427,289 size=700x448
2026-12-03 08:57:31 UTC  CROP  P06 P06_c01.jpg scan_box=558,370,810,455 size=700x236
2026-12-03 08:57:31 UTC  CROP  P07 P07_c01.jpg scan_box=738,427,810,496 size=700x671
2026-12-03 08:57:31 UTC  CROP  P08 P08_c01.jpg scan_box=1246,423,1374,488 size=700x355
2026-12-03 08:57:31 UTC  CROP  P09 P09_c01.jpg scan_box=1154,511,1251,591 size=700x577
2026-12-03 08:57:31 UTC  CROP  P10 P10_c01.jpg scan_box=1317,509,1413,591 size=700x598
2026-12-03 08:57:31 UTC  CROP  P12 P12_c01.jpg scan_box=609,594,684,658 size=700x597
2026-12-03 08:57:32 UTC  CROP  P13 P13_c01.jpg scan_box=344,694,436,765 size=700x540
2026-12-03 08:57:32 UTC  CROP  P17 P17_c01.jpg scan_box=1201,848,1282,906 size=700x501
2026-12-03 08:57:32 UTC  CROP  P18 P18_c01.jpg scan_box=359,938,493,1002 size=700x334
2026-12-03 08:57:32 UTC  CROP  P19 P19_c01.jpg scan_box=711,937,816,994 size=700x380
2026-12-03 08:57:32 UTC  CROP  P20 P20_c01.jpg scan_box=564,1114,880,1194 size=700x177
2026-12-03 08:57:32 UTC  CROP  P22 P22_c01.jpg scan_box=224,1256,733,1340 size=700x116
2026-12-03 08:57:33 UTC  CROP  P23 P23_c01.jpg scan_box=1332,1222,1459,1310 size=700x485
2026-12-03 08:57:33 UTC  CROP  P24 P24_c01.jpg scan_box=239,1385,461,1464 size=700x249
2026-12-03 08:57:33 UTC  CROP  P31 P31_c01.jpg scan_box=249,1525,549,1643 size=700x275
2026-12-03 08:57:33 UTC  CROP  P32 P32_c01.jpg scan_box=275,1580,352,1656 size=700x691
2026-12-03 08:57:33 UTC  CROP  P33 P33_c01.jpg scan_box=1171,1530,1446,1618 size=700x224
2026-12-03 08:57:33 UTC  CROP  P34 P34_c01.jpg scan_box=560,1629,951,1722 size=700x166
2026-12-03 08:57:33 UTC  CROP  P35 P35_c01.jpg scan_box=255,1802,595,1870 size=700x140 on=G05
2026-12-03 08:57:34 UTC  CROP  P37 P37_c01.jpg scan_box=1039,1755,1128,1830 size=700x590 on=G05
2026-12-03 08:57:34 UTC  CROP  P38 P38_c01.jpg scan_box=1185,1785,1235,1849 size=547x700 on=G05
2026-12-03 08:57:34 UTC  CROP  P41 P41_c01.jpg scan_box=733,1888,808,1940 size=700x485
2026-12-03 08:58:30 UTC  CROP  P04 P04_c03.jpg scan_box=1291,60,1410,239 size=465x700 on=G01
2026-12-03 08:58:30 UTC  CROP  P01 P01_c02.jpg scan_box=929,54,1147,144 size=700x289 on=G01
2026-12-03 08:58:30 UTC  CROP  P40 P40_c01.jpg scan_box=370,1885,500,1936 size=700x275 on=G05
2026-12-03 08:59:20 UTC  READINGS  places=30 letters=60 seen_sha256=eeec31779c16d450d8f487bd5ef3784e85fb85822055b4b802bff803d1c7bdca
2026-12-03 09:00:25 UTC  CROP  P23 P23_c02.jpg scan_box=1135,1267,1442,1345 size=700x178 on=G03
2026-12-03 09:00:25 UTC  CROP  X01 X01_c01.jpg scan_box=800,1712,980,1771 size=700x229 on=G05
2026-12-03 09:02:28 UTC  APPLY  places=30 changed=9 page_sha256=16ea32483cc77dacb0f060d09465d873827b58f9910a3a66a6a2c5773bfbbebf answers_sha256=821f0cb348c44a23581cc3e0da6dfd5cc92478bcb8b06eb53e935e9f8b2bcfdb unknown_commands=0
2026-12-03 09:02:28 UTC  DONE  all conditions hold
2026-12-03 09:04:45 UTC  APPLY  places=30 changed=9 page_sha256=16ea32483cc77dacb0f060d09465d873827b58f9910a3a66a6a2c5773bfbbebf answers_sha256=af86a65f6dd288b7100659f0f8af325ec21ac4574c2d2987e50c8833a08d3386 unknown_commands=0
2026-12-03 09:04:46 UTC  DONE  all conditions hold
2026-12-03 09:05:24 UTC  DONE  all conditions hold
```
