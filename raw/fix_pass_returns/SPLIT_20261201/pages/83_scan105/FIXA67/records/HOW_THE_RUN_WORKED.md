# How the run worked: FIXA67_83_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA67_83_105

Page: cote 83, scan 105. Written by tools/done.py from out/progress.log, 2026-12-01 15:29:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:13:20 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=11
2026-12-01 15:13:40 UTC  CROP  P01 P01_c01.jpg scan_box=599,66,832,294 size=700x685
2026-12-01 15:13:40 UTC  CROP  P01 P01_c02.jpg scan_box=799,104,954,156 size=700x235
2026-12-01 15:13:40 UTC  CROP  P02 P02_c01.jpg scan_box=853,431,1036,571 size=700x536
2026-12-01 15:13:40 UTC  CROP  P03 P03_c01.jpg scan_box=637,727,928,826 size=700x238
2026-12-01 15:13:40 UTC  CROP  P03 P03_c02.jpg scan_box=645,801,921,966 size=700x418
2026-12-01 15:13:40 UTC  CROP  P03 P03_c03.jpg scan_box=1162,695,1415,806 size=700x307
2026-12-01 15:13:40 UTC  CROP  P03 P03_c04.jpg scan_box=1407,685,1596,807 size=700x452
2026-12-01 15:13:40 UTC  CROP  P04 P04_c01.jpg scan_box=796,1047,1029,1175 size=700x385
2026-12-01 15:13:40 UTC  CROP  P04 P04_c02.jpg scan_box=1067,1026,1318,1141 size=700x321
2026-12-01 15:13:40 UTC  CROP  P05 P05_c01.jpg scan_box=810,1937,1003,2053 size=700x421
2026-12-01 15:13:40 UTC  CROP  P06 P06_c01.jpg scan_box=313,2054,1029,2163 size=700x107
2026-12-01 15:13:40 UTC  CROP  P07 P07_c01.jpg scan_box=339,2104,416,2212 size=499x700
2026-12-01 15:13:40 UTC  CROP  P08 P08_c01.jpg scan_box=422,2100,598,2208 size=700x430
2026-12-01 15:13:40 UTC  CROP  P09 P09_c01.jpg scan_box=597,2113,1043,2207 size=700x148
2026-12-01 15:13:41 UTC  CROP  P10 P10_c01.jpg scan_box=340,2194,908,2289 size=700x117
2026-12-01 15:13:41 UTC  CROP  P13 P13_c01.jpg scan_box=163,438,446,618 size=700x445 on=page.jpg
2026-12-01 15:13:41 UTC  CROP  P13 P13_c02.jpg scan_box=1008,1591,1630,1827 size=700x266 on=page.jpg
2026-12-01 15:14:05 UTC  READINGS  places=12 letters=19 seen_sha256=6bf73d10512b7b8bcb5224223f8f00ac2012dd4c69af109923865014aa1aa990
2026-12-01 15:14:27 UTC  CROP  P06 P06_c02.jpg scan_box=1109,1932,1532,2052 size=700x199
2026-12-01 15:14:27 UTC  CROP  P06 P06_c03.jpg scan_box=308,2057,652,2153 size=700x195
2026-12-01 15:14:27 UTC  CROP  P06 P06_c04.jpg scan_box=636,2053,1025,2141 size=700x158
2026-12-01 15:14:27 UTC  CROP  P09 P09_c02.jpg scan_box=629,2097,1056,2186 size=700x146
2026-12-01 15:14:27 UTC  CROP  P10 P10_c02.jpg scan_box=918,2176,1305,2271 size=700x172
2026-12-01 15:14:27 UTC  CROP  P03 P03_c05.jpg scan_box=1337,711,1551,788 size=700x252
2026-12-01 15:15:22 UTC  APPLY  places=12 changed=6 page_sha256=9b4e746e03bf5c08060d16dbc1bf7a0a568d0ba0e5e4890da55152bffecffb78 answers_sha256=ecaedfb44439e60b6830f86d66165bb4a0181ca2bbab4122d5a4a0b4d9f643ca unknown_commands=0
2026-12-01 15:15:30 UTC  DONE  all conditions hold
2026-12-01 15:29:57 UTC  DONE  all conditions hold
```
