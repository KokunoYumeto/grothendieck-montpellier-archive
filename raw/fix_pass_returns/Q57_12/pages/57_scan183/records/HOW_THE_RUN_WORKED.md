# How the run worked: Q57_12_57_183

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_12_57_183

Page: cote 57, scan 183. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:16 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=22
2026-12-03 15:20:21 UTC  CROP  P01 P01_c01.jpg scan_box=675,75,787,151 size=700x475
2026-12-03 15:20:21 UTC  CROP  P02 P02_c01.jpg scan_box=1208,54,1671,179 size=700x189
2026-12-03 15:20:22 UTC  CROP  P03 P03_c01.jpg scan_box=619,283,777,382 size=700x439
2026-12-03 15:20:22 UTC  CROP  P04 P04_c01.jpg scan_box=1067,393,1287,504 size=700x353
2026-12-03 15:20:22 UTC  CROP  P05 P05_c01.jpg scan_box=513,627,753,731 size=700x303
2026-12-03 15:20:22 UTC  CROP  P05 P05_c02.jpg scan_box=724,624,919,706 size=700x294
2026-12-03 15:20:23 UTC  CROP  P06 P06_c01.jpg scan_box=1027,644,1122,705 size=700x449
2026-12-03 15:20:23 UTC  CROP  P08 P08_c01.jpg scan_box=437,871,555,959 size=700x522
2026-12-03 15:20:23 UTC  CROP  P09 P09_c01.jpg scan_box=449,980,761,1075 size=700x213
2026-12-03 15:20:23 UTC  CROP  P10 P10_c01.jpg scan_box=721,1143,871,1225 size=700x383
2026-12-03 15:20:23 UTC  CROP  P11 P11_c01.jpg scan_box=735,1238,885,1316 size=700x364
2026-12-03 15:20:24 UTC  CROP  P12 P12_c01.jpg scan_box=1232,1335,1369,1392 size=700x291
2026-12-03 15:20:24 UTC  CROP  P15 P15_c01.jpg scan_box=1282,1524,1421,1586 size=700x312
2026-12-03 15:20:24 UTC  CROP  P17 P17_c01.jpg scan_box=1116,1639,1184,1680 size=700x422
2026-12-03 15:20:24 UTC  CROP  P18 P18_c01.jpg scan_box=756,1723,824,1782 size=700x607
2026-12-03 15:20:25 UTC  CROP  P20 P20_c01.jpg scan_box=772,1818,840,1888 size=680x700
2026-12-03 15:20:25 UTC  CROP  P21 P21_c01.jpg scan_box=1054,1812,1232,1879 size=700x263
2026-12-03 15:20:25 UTC  CROP  P22 P22_c01.jpg scan_box=764,1917,1034,2046 size=700x334
2026-12-03 15:20:25 UTC  CROP  P22 P22_c02.jpg scan_box=1042,1904,1304,1993 size=700x238
2026-12-03 15:20:26 UTC  CROP  P24 P24_c01.jpg scan_box=43,1146,481,1585 size=698x700
2026-12-03 15:20:26 UTC  CROP  P25 P25_c01.jpg scan_box=405,1756,712,1884 size=700x292
2026-12-03 15:21:43 UTC  READINGS  places=21 letters=39 seen_sha256=ac4d37ad813886cb8f70d911241e3a6e4b702fbc88b73fa6d1609712d4acdad2
2026-12-03 15:25:15 UTC  APPLY  places=21 changed=7 page_sha256=5d5bc5cb17e6074589b2b078f898afbed0d6813fdb05727ccf3cd080dbcf1ed3 answers_sha256=e8dc5798f1771c924c8398028c4576b8b6346ed01dce67f84a0c87f39a3cd991 unknown_commands=0
2026-12-03 15:25:15 UTC  DONE  all conditions hold
```
