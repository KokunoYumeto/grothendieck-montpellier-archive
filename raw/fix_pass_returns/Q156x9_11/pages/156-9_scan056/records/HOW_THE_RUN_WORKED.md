# How the run worked: Q156x9_11_156-9_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_11_156-9_056

Page: cote 156-9, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 13:10:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:02:52 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=17
2026-12-03 13:04:05 UTC  CROP  P01 P01_c01.jpg scan_box=509,166,888,263 size=700x179
2026-12-03 13:04:05 UTC  CROP  P02 P02_c01.jpg scan_box=1479,270,1662,341 size=700x272
2026-12-03 13:04:05 UTC  CROP  P03 P03_c01.jpg scan_box=399,348,491,418 size=700x533
2026-12-03 13:04:05 UTC  CROP  P04 P04_c01.jpg scan_box=961,555,1176,654 size=700x322
2026-12-03 13:04:05 UTC  CROP  P04 P04_c02.jpg scan_box=516,537,843,652 size=700x246
2026-12-03 13:04:06 UTC  CROP  P06 P06_c01.jpg scan_box=1338,674,1601,732 size=700x154
2026-12-03 13:04:06 UTC  CROP  P07 P07_c01.jpg scan_box=867,793,1115,885 size=700x260
2026-12-03 13:04:06 UTC  CROP  P08 P08_c01.jpg scan_box=942,937,1182,1019 size=700x239
2026-12-03 13:04:06 UTC  CROP  P09 P09_c01.jpg scan_box=291,1157,562,1254 size=700x251
2026-12-03 13:04:06 UTC  CROP  P10 P10_c01.jpg scan_box=884,1127,1151,1237 size=700x288
2026-12-03 13:04:06 UTC  CROP  P11 P11_c01.jpg scan_box=302,1432,549,1524 size=700x261
2026-12-03 13:04:07 UTC  CROP  P12 P12_c01.jpg scan_box=1083,1359,1500,1438 size=700x133
2026-12-03 13:04:07 UTC  CROP  P13 P13_c01.jpg scan_box=526,1489,1121,1591 size=700x120
2026-12-03 13:04:07 UTC  CROP  P14 P14_c01.jpg scan_box=965,1832,1075,1900 size=700x433
2026-12-03 13:04:07 UTC  CROP  P14 P14_c02.jpg scan_box=541,1834,611,1899 size=700x650
2026-12-03 13:04:07 UTC  CROP  P15 P15_c01.jpg scan_box=638,1916,726,1998 size=700x652
2026-12-03 13:04:07 UTC  CROP  P16 P16_c01.jpg scan_box=306,2026,721,2124 size=700x165
2026-12-03 13:04:08 UTC  CROP  P17 P17_c01.jpg scan_box=583,2111,674,2199 size=700x677
2026-12-03 13:04:08 UTC  CROP  P17 P17_c02.jpg scan_box=1054,2112,1252,2183 size=700x251
2026-12-03 13:05:38 UTC  READINGS  places=16 letters=28 seen_sha256=fb9c8fa607e0057bec54674e540f015967b4b923bf00486db129758749a65b4f
2026-12-03 13:07:18 UTC  CROP  P12 P12_c02.jpg scan_box=1110,1436,1384,1494 size=700x148
2026-12-03 13:07:18 UTC  CROP  P16 P16_c02.jpg scan_box=548,2008,714,2091 size=700x350
2026-12-03 13:07:18 UTC  CROP  P17 P17_c03.jpg scan_box=955,2097,1064,2184 size=700x559
2026-12-03 13:09:53 UTC  APPLY  places=16 changed=10 page_sha256=9f3ab150703f3dd607a46d62b4f627f81d815c4858781957e5b4431defe86e82 answers_sha256=2d80f01b8a7e6c7780cd0f84493d65d5b495510b90c785c57724554230ceec2a unknown_commands=0
2026-12-03 13:09:53 UTC  DONE  all conditions hold
2026-12-03 13:10:40 UTC  DONE  all conditions hold
```
