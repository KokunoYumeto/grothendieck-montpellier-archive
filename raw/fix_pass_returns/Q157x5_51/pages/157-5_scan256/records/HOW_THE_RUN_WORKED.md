# How the run worked: Q157x5_51_157-5_256

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_51_157-5_256

Page: cote 157-5, scan 256. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:12 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=39
2026-12-03 15:38:27 UTC  CROP  P02 P02_c01.jpg scan_box=1203,97,1539,192 size=700x198
2026-12-03 15:38:27 UTC  CROP  P05 P05_c01.jpg scan_box=1235,257,1337,341 size=700x576
2026-12-03 15:38:28 UTC  CROP  P06 P06_c01.jpg scan_box=514,344,778,438 size=700x249
2026-12-03 15:38:28 UTC  CROP  P12 P12_c01.jpg scan_box=560,767,683,841 size=700x421
2026-12-03 15:38:28 UTC  CROP  P15 P15_c01.jpg scan_box=735,910,891,1011 size=700x453
2026-12-03 15:38:29 UTC  CROP  P20 P20_c01.jpg scan_box=1304,1090,1489,1180 size=700x341
2026-12-03 15:38:29 UTC  CROP  P25 P25_c01.jpg scan_box=1088,1396,1208,1465 size=700x402
2026-12-03 15:38:29 UTC  CROP  P29 P29_c01.jpg scan_box=925,1654,1030,1758 size=700x693
2026-12-03 15:38:29 UTC  CROP  P32 P32_c01.jpg scan_box=764,1774,858,1859 size=700x633
2026-12-03 15:38:30 UTC  CROP  P35 P35_c01.jpg scan_box=1368,1842,1503,1926 size=700x436
2026-12-03 15:38:30 UTC  CROP  P36 P36_c01.jpg scan_box=679,1959,1098,2077 size=700x197
2026-12-03 15:38:31 UTC  CROP  P36 P36_c02.jpg scan_box=1243,1894,1559,2023 size=700x286
2026-12-03 15:38:31 UTC  CROP  P37 P37_c01.jpg scan_box=794,1999,1287,2116 size=700x166
2026-12-03 15:38:31 UTC  CROP  P39 P39_c01.jpg scan_box=1150,2195,1574,2290 size=700x157
2026-12-03 15:38:31 UTC  CROP  P40 P40_c01.jpg scan_box=40,1896,329,2244 size=581x700 on=G04
2026-12-03 15:40:06 UTC  CROP  P37 P37_c02.jpg scan_box=300,2056,1091,2185 size=700x114
2026-12-03 15:40:51 UTC  READINGS  places=14 letters=14 seen_sha256=eb4071e3aa8c6f4d6946385f1a32b416c22db3399e67004418a6d64d3e77f0f4
2026-12-03 15:43:06 UTC  CROP  P37 P37_c03.jpg scan_box=954,2029,1051,2105 size=700x548
2026-12-03 15:44:44 UTC  APPLY  places=14 changed=13 page_sha256=87509540402a80005d7683c319992b984d510afaf45fdd1857e45c28433e4773 answers_sha256=6115b703d4247911d8cca202e5a0a89046cbfd4b8a6753b0d2cd683ee3766647 unknown_commands=0
2026-12-03 15:44:44 UTC  DONE  all conditions hold
```
