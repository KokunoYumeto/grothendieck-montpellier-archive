# How the run worked: Q157x5_41_157-5_207

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_41_157-5_207

Page: cote 157-5, scan 207. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P07 (none (G01 x0.92)).

## The log

```
2026-12-03 15:38:27 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=32
2026-12-03 15:39:58 UTC  CROP  P01 P01_c01.jpg scan_box=1223,97,1355,174 size=700x408
2026-12-03 15:39:58 UTC  CROP  P02 P02_c01.jpg scan_box=713,183,936,274 size=700x286
2026-12-03 15:39:59 UTC  CROP  P02 P02_c02.jpg scan_box=1007,146,1270,243 size=700x258
2026-12-03 15:39:59 UTC  CROP  P14 P14_c01.jpg scan_box=1165,833,1644,948 size=700x168
2026-12-03 15:39:59 UTC  CROP  P16 P16_c01.jpg scan_box=540,1018,1376,1144 size=700x106
2026-12-03 15:40:00 UTC  CROP  P16 P16_c02.jpg scan_box=291,1139,916,1263 size=700x139
2026-12-03 15:40:00 UTC  CROP  P22 P22_c01.jpg scan_box=964,1450,1302,1550 size=700x207
2026-12-03 15:40:00 UTC  CROP  P22 P22_c02.jpg scan_box=1310,1405,1585,1513 size=700x275
2026-12-03 15:40:01 UTC  CROP  P24 P24_c01.jpg scan_box=1327,1635,1442,1715 size=700x487
2026-12-03 15:40:01 UTC  CROP  P25 P25_c01.jpg scan_box=647,1755,1053,1854 size=700x171
2026-12-03 15:40:01 UTC  CROP  P26 P26_c01.jpg scan_box=725,1831,997,1948 size=700x301
2026-12-03 15:40:01 UTC  CROP  P26 P26_c02.jpg scan_box=1044,1809,1336,1919 size=700x264
2026-12-03 15:40:02 UTC  CROP  P27 P27_c01.jpg scan_box=1391,1816,1608,1919 size=700x332
2026-12-03 15:40:02 UTC  CROP  P32 P32_c01.jpg scan_box=310,2287,557,2353 size=700x187
2026-12-03 15:40:02 UTC  CROP  P32 P32_c02.jpg scan_box=1212,2209,1417,2319 size=700x376
2026-12-03 15:40:02 UTC  CROP  P23 P23_c01.jpg scan_box=1309,1524,1522,1611 size=700x286 on=G04
2026-12-03 15:41:24 UTC  READINGS  places=11 letters=11 seen_sha256=ece3eef21b9a59ee1a15a74e06f0477571d44d117e01c27b57bf22e9157ab6fb
2026-12-03 15:43:55 UTC  APPLY  places=11 changed=10 page_sha256=06a0a2b1b392d69b263e172939c89403294688c72ceedf04b26c60ff64f296b0 answers_sha256=ec1a108ab4b44fc37201a94246ed164655f0e5c908af38e506968b9eebaa69b0 unknown_commands=0
2026-12-03 15:43:55 UTC  DONE  all conditions hold
2026-12-03 16:00:44 UTC  DONE  all conditions hold
```
