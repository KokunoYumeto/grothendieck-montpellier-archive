# How the run worked: Q156x9_16_156-9_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_16_156-9_080

Page: cote 156-9, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 12:16:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:09:32 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=24
2026-12-03 12:10:24 UTC  CROP  P01 P01_c01.jpg scan_box=700,83,790,167 size=700x653
2026-12-03 12:10:25 UTC  CROP  P02 P02_c01.jpg scan_box=1069,167,1152,248 size=700x683
2026-12-03 12:10:25 UTC  CROP  P03 P03_c01.jpg scan_box=222,273,417,373 size=700x359
2026-12-03 12:10:25 UTC  CROP  P04 P04_c01.jpg scan_box=712,373,824,485 size=700x700
2026-12-03 12:10:25 UTC  CROP  P05 P05_c01.jpg scan_box=1444,390,1535,501 size=574x700
2026-12-03 12:10:25 UTC  CROP  P07 P07_c01.jpg scan_box=661,684,1216,790 size=700x134
2026-12-03 12:10:25 UTC  CROP  P08 P08_c01.jpg scan_box=250,799,558,913 size=700x259
2026-12-03 12:10:25 UTC  CROP  P09 P09_c01.jpg scan_box=266,904,443,1002 size=700x388
2026-12-03 12:10:26 UTC  CROP  P11 P11_c01.jpg scan_box=952,1270,1171,1376 size=700x339
2026-12-03 12:10:26 UTC  CROP  P12 P12_c01.jpg scan_box=440,1456,723,1582 size=700x312
2026-12-03 12:10:26 UTC  CROP  P13 P13_c01.jpg scan_box=1380,1396,1635,1561 size=700x453
2026-12-03 12:10:26 UTC  CROP  P14 P14_c01.jpg scan_box=256,1592,362,1675 size=700x548
2026-12-03 12:10:26 UTC  CROP  P15 P15_c01.jpg scan_box=469,1582,737,1733 size=700x394
2026-12-03 12:10:26 UTC  CROP  P16 P16_c01.jpg scan_box=219,1716,319,1850 size=522x700
2026-12-03 12:10:27 UTC  CROP  P17 P17_c01.jpg scan_box=255,1850,376,1959 size=700x631
2026-12-03 12:10:27 UTC  CROP  P17 P17_c02.jpg scan_box=830,1817,1083,1938 size=700x335
2026-12-03 12:10:27 UTC  CROP  P17 P17_c03.jpg scan_box=1247,1802,1668,1940 size=700x229
2026-12-03 12:10:27 UTC  CROP  P18 P18_c01.jpg scan_box=407,1923,690,2030 size=700x265
2026-12-03 12:10:27 UTC  CROP  P19 P19_c01.jpg scan_box=375,2023,603,2131 size=700x332
2026-12-03 12:10:27 UTC  CROP  P20 P20_c01.jpg scan_box=1027,1983,1246,2084 size=700x323
2026-12-03 12:10:27 UTC  CROP  P21 P21_c01.jpg scan_box=1250,1977,1633,2081 size=700x190
2026-12-03 12:10:28 UTC  CROP  P22 P22_c01.jpg scan_box=379,2172,566,2255 size=700x311
2026-12-03 12:10:28 UTC  CROP  P23 P23_c01.jpg scan_box=962,2192,1289,2271 size=700x169
2026-12-03 12:10:28 UTC  CROP  P24 P24_c01.jpg scan_box=1071,2245,1309,2332 size=700x256
2026-12-03 12:10:28 UTC  CROP  P25 P25_c01.jpg scan_box=12,25,308,560 size=387x700 on=G01
2026-12-03 12:10:28 UTC  CROP  P26 P26_c01.jpg scan_box=3,669,487,1196 size=643x700
2026-12-03 12:10:28 UTC  CROP  P26 P26_c02.jpg scan_box=0,1104,451,1507 size=700x625
2026-12-03 12:12:09 UTC  CROP  P18 P18_c02.jpg scan_box=1007,2138,1250,2221 size=700x239 on=G06
2026-12-03 12:13:02 UTC  READINGS  places=25 letters=47 seen_sha256=f4989c8ff985b55dedeb6e216139a7c2c88f8e7e74cd5328875ba43e993ee7f0
2026-12-03 12:14:30 UTC  CROP  X01 X01_c01.jpg scan_box=612,2291,1169,2360 size=700x87 on=G06
2026-12-03 12:16:02 UTC  APPLY  places=25 changed=14 page_sha256=722d75adab5a0c3529e6b2f66cc4a64c970fbb2d86a5f98a6ad400e529298e7f answers_sha256=9f0d8777927afefb27376b9fe392370b2e62ab8109e0c5ea9e9c6d73c27dd00d unknown_commands=0
2026-12-03 12:16:02 UTC  DONE  all conditions hold
```
