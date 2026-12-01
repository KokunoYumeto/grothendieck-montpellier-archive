# How the run worked: P83_01_83_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P83_01_83_003

Page: cote 83, scan 3. Written by tools/done.py from out/progress.log, 2026-12-01 18:41:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:36:29 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=27
2026-12-01 18:37:48 UTC  CROP  P01 P01_c01.jpg scan_box=832,43,1019,136 size=700x348
2026-12-01 18:37:48 UTC  CROP  P02 P02_c01.jpg scan_box=191,135,604,195 size=700x102
2026-12-01 18:37:49 UTC  CROP  P02 P02_c02.jpg scan_box=601,141,956,193 size=700x103
2026-12-01 18:37:49 UTC  CROP  P04 P04_c01.jpg scan_box=183,413,537,527 size=700x225
2026-12-01 18:37:49 UTC  CROP  P07 P07_c01.jpg scan_box=175,746,249,811 size=700x615
2026-12-01 18:37:50 UTC  CROP  P08 P08_c01.jpg scan_box=181,824,343,888 size=700x277
2026-12-01 18:37:50 UTC  CROP  P10 P10_c01.jpg scan_box=674,713,881,777 size=700x216
2026-12-01 18:37:50 UTC  CROP  P13 P13_c01.jpg scan_box=363,1085,588,1157 size=700x224
2026-12-01 18:37:51 UTC  CROP  P14 P14_c01.jpg scan_box=313,1229,495,1300 size=700x273
2026-12-01 18:37:51 UTC  CROP  P14 P14_c02.jpg scan_box=311,1293,671,1376 size=700x161
2026-12-01 18:37:52 UTC  CROP  P15 P15_c01.jpg scan_box=291,1389,891,1533 size=700x168
2026-12-01 18:37:53 UTC  CROP  P16 P16_c01.jpg scan_box=1098,1389,1356,1472 size=700x225
2026-12-01 18:37:54 UTC  CROP  P20 P20_c01.jpg scan_box=201,2142,345,2196 size=700x262
2026-12-01 18:37:55 UTC  CROP  P21 P21_c01.jpg scan_box=123,2082,681,2164 size=700x103
2026-12-01 18:37:57 UTC  CROP  P22 P22_c01.jpg scan_box=1295,2024,1467,2084 size=700x244
2026-12-01 18:37:57 UTC  CROP  P23 P23_c01.jpg scan_box=642,2036,813,2096 size=700x246
2026-12-01 18:37:58 UTC  CROP  P24 P24_c01.jpg scan_box=36,2036,287,2113 size=700x215
2026-12-01 18:37:59 UTC  CROP  P25 P25_c01.jpg scan_box=824,1984,973,2051 size=700x315
2026-12-01 18:38:00 UTC  CROP  P26 P26_c01.jpg scan_box=249,1977,457,2051 size=700x249
2026-12-01 18:38:00 UTC  CROP  P27 P27_c01.jpg scan_box=1161,1919,1276,1977 size=700x353
2026-12-01 18:38:01 UTC  CROP  P28 P28_c01.jpg scan_box=1253,42,1551,372 size=632x700 on=G01
2026-12-01 18:38:48 UTC  CROP  P28 P28_c02.jpg scan_box=1387,100,1477,177 size=700x599 on=G01
2026-12-01 18:38:48 UTC  CROP  P02 P02_c03.jpg scan_box=190,71,264,135 size=700x605
2026-12-01 18:38:48 UTC  CROP  P16 P16_c02.jpg scan_box=309,1453,622,1541 size=700x197
2026-12-01 18:39:24 UTC  READINGS  places=19 letters=38 seen_sha256=c9dbdaaf8ffef2c8879d4cb4cd9b14ac29f220665a843a269cc8171d22d34ec4
2026-12-01 18:39:37 UTC  CROP  P02 P02_c04.jpg scan_box=265,89,382,139 size=700x299
2026-12-01 18:41:54 UTC  APPLY  places=19 changed=7 page_sha256=914bdb1c621dcf4f808d27d25bc8ce3c177f5a2baab9650fb18bbf7b05731938 answers_sha256=597596e56e4afb4c4fc32b927136d9437a61357d4e7b259d3c8e23c3268bde93 unknown_commands=0
2026-12-01 18:41:55 UTC  DONE  all conditions hold
```
