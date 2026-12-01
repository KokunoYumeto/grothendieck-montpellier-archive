# How the run worked: N34_18_34_195

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_18_34_195

Page: cote 34, scan 195. Written by tools/done.py from out/progress.log, 2026-12-01 18:02:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:55:49 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=17
2026-12-01 17:56:51 UTC  CROP  P01 P01_c01.jpg scan_box=590,94,881,160 size=700x159
2026-12-01 17:56:51 UTC  CROP  P02 P02_c01.jpg scan_box=1336,63,1583,153 size=700x255
2026-12-01 17:56:52 UTC  CROP  P03 P03_c01.jpg scan_box=479,142,787,231 size=700x202
2026-12-01 17:56:52 UTC  CROP  P03 P03_c02.jpg scan_box=845,136,1160,226 size=700x200
2026-12-01 17:56:52 UTC  CROP  P04 P04_c01.jpg scan_box=571,251,841,320 size=700x179
2026-12-01 17:56:53 UTC  CROP  P10 P10_c01.jpg scan_box=552,677,767,760 size=700x270
2026-12-01 17:56:53 UTC  CROP  P11 P11_c01.jpg scan_box=1019,739,1334,819 size=700x178
2026-12-01 17:56:53 UTC  CROP  P12 P12_c01.jpg scan_box=459,836,774,952 size=700x258
2026-12-01 17:56:54 UTC  CROP  P13 P13_c01.jpg scan_box=309,938,910,1031 size=700x108
2026-12-01 17:56:54 UTC  CROP  P14 P14_c01.jpg scan_box=1235,990,1494,1086 size=700x259
2026-12-01 17:56:54 UTC  CROP  P20 P20_c01.jpg scan_box=322,1457,439,1521 size=700x383
2026-12-01 17:56:54 UTC  CROP  P21 P21_c01.jpg scan_box=452,1424,590,1535 size=700x563
2026-12-01 17:56:55 UTC  CROP  P23 P23_c01.jpg scan_box=820,1528,1001,1610 size=700x317
2026-12-01 17:56:55 UTC  CROP  P23 P23_c02.jpg scan_box=977,1492,1224,1610 size=700x334
2026-12-01 17:56:55 UTC  CROP  P30 P30_c01.jpg scan_box=1147,1755,1260,1827 size=700x446
2026-12-01 17:56:56 UTC  CROP  P33 P33_c01.jpg scan_box=746,1964,1179,2052 size=700x142
2026-12-01 17:56:56 UTC  CROP  P37 P37_c01.jpg scan_box=630,1449,1153,1563 size=700x153 on=G03
2026-12-01 17:56:56 UTC  CROP  P37 P37_c02.jpg scan_box=1148,1409,1650,1511 size=700x142 on=G03
2026-12-01 17:58:32 UTC  READINGS  places=15 letters=29 seen_sha256=555daf27a23c2a9ffdedb972eca38124345bc5b54aa5e9b0ec5f861081890df1
2026-12-01 18:00:03 UTC  CROP  P33 P33_c02.jpg scan_box=844,1971,941,2032 size=700x440
2026-12-01 18:01:47 UTC  APPLY  places=15 changed=7 page_sha256=e53a38d72b99124882b4612f3e2f4a13eb822d0d28e5ba21815e454e0344c415 answers_sha256=13edfce98fc2b62d6c83de7bc0ac280b0ca6ff5d2103baa6e102b4e665d99c78 unknown_commands=0
2026-12-01 18:01:47 UTC  DONE  all conditions hold
2026-12-01 18:02:40 UTC  DONE  all conditions hold
```
