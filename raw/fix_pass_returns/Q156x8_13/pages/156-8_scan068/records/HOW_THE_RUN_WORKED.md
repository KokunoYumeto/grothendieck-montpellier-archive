# How the run worked: Q156x8_13_156-8_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_13_156-8_068

Page: cote 156-8, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 12:15:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 14 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:02:43 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=27
2026-12-03 12:03:55 UTC  CROP  P01 P01_c01.jpg scan_box=1490,187,1580,326 size=453x700
2026-12-03 12:03:55 UTC  CROP  P02 P02_c01.jpg scan_box=319,328,506,391 size=700x236
2026-12-03 12:03:55 UTC  CROP  P02 P02_c02.jpg scan_box=919,298,1105,380 size=700x309
2026-12-03 12:03:56 UTC  CROP  P03 P03_c01.jpg scan_box=1386,278,1549,392 size=700x490
2026-12-03 12:03:56 UTC  CROP  P04 P04_c01.jpg scan_box=393,496,656,574 size=700x208
2026-12-03 12:03:56 UTC  CROP  P05 P05_c01.jpg scan_box=336,715,601,788 size=700x193
2026-12-03 12:03:56 UTC  CROP  P07 P07_c01.jpg scan_box=532,788,718,884 size=700x361
2026-12-03 12:03:56 UTC  CROP  P08 P08_c01.jpg scan_box=778,757,875,847 size=700x649
2026-12-03 12:03:56 UTC  CROP  P10 P10_c01.jpg scan_box=313,1024,396,1102 size=700x658
2026-12-03 12:03:56 UTC  CROP  P11 P11_c01.jpg scan_box=504,1108,887,1195 size=700x159
2026-12-03 12:03:57 UTC  CROP  P11 P11_c02.jpg scan_box=1095,1067,1282,1182 size=700x430
2026-12-03 12:03:57 UTC  CROP  P12 P12_c01.jpg scan_box=307,1212,445,1302 size=700x457
2026-12-03 12:03:57 UTC  CROP  P12 P12_c02.jpg scan_box=577,1222,932,1337 size=700x227
2026-12-03 12:03:57 UTC  CROP  P12 P12_c03.jpg scan_box=1190,1212,1450,1331 size=700x320
2026-12-03 12:03:57 UTC  CROP  P13 P13_c01.jpg scan_box=342,1374,536,1456 size=700x296
2026-12-03 12:03:57 UTC  CROP  P15 P15_c01.jpg scan_box=337,1552,461,1641 size=700x502
2026-12-03 12:03:57 UTC  CROP  P16 P16_c01.jpg scan_box=1117,1503,1287,1581 size=700x321
2026-12-03 12:03:58 UTC  CROP  P18 P18_c01.jpg scan_box=1117,1626,1365,1732 size=700x299
2026-12-03 12:03:58 UTC  CROP  P19 P19_c01.jpg scan_box=892,1719,1290,1842 size=700x216
2026-12-03 12:03:58 UTC  CROP  P20 P20_c01.jpg scan_box=877,1849,1146,1929 size=700x208
2026-12-03 12:03:58 UTC  CROP  P21 P21_c01.jpg scan_box=536,1917,804,1988 size=700x185
2026-12-03 12:03:58 UTC  CROP  P21 P21_c02.jpg scan_box=1129,1860,1357,1969 size=700x335
2026-12-03 12:03:58 UTC  CROP  P22 P22_c01.jpg scan_box=368,2064,550,2158 size=700x362
2026-12-03 12:03:59 UTC  CROP  P23 P23_c01.jpg scan_box=1110,2005,1206,2099 size=700x685
2026-12-03 12:03:59 UTC  CROP  P24 P24_c01.jpg scan_box=1206,1987,1425,2084 size=700x310
2026-12-03 12:03:59 UTC  CROP  P26 P26_c01.jpg scan_box=777,2099,915,2186 size=700x441
2026-12-03 12:03:59 UTC  CROP  P27 P27_c01.jpg scan_box=1105,2088,1219,2164 size=700x467
2026-12-03 12:05:39 UTC  READINGS  places=24 letters=46 seen_sha256=fe6362b1caef26495765d70245d5fb189a5f3f2356e3a986dc7f9e046ece0c91
2026-12-03 12:06:48 UTC  CROP  P21 P21_c03.jpg scan_box=528,1850,1005,1990 size=700x205
2026-12-03 12:06:48 UTC  CROP  P12 P12_c04.jpg scan_box=1347,1191,1654,1355 size=700x374 on=page.jpg
2026-12-03 12:06:48 UTC  CROP  P19 P19_c02.jpg scan_box=495,1743,709,1832 size=700x291
2026-12-03 12:08:40 UTC  APPLY  places=24 changed=14 page_sha256=c7b5fe2c79ed473ddc069e22229c3c0307dc4507dd583e434b8939f6f593d70e answers_sha256=ee8f770998364c0512c11286c3569a04f9f73ba14fda8291bf2bb35386ed1489 unknown_commands=0
2026-12-03 12:08:40 UTC  DONE  all conditions hold
2026-12-03 12:15:44 UTC  DONE  all conditions hold
```
