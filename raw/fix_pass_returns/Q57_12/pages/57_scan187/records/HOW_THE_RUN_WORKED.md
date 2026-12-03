# How the run worked: Q57_12_57_187

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_12_57_187

Page: cote 57, scan 187. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:03 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=20
2026-12-03 15:33:20 UTC  CROP  P02 P02_c01.jpg scan_box=960,236,1145,298 size=700x235
2026-12-03 15:33:20 UTC  CROP  P03 P03_c01.jpg scan_box=263,350,400,416 size=700x337
2026-12-03 15:33:21 UTC  CROP  P04 P04_c01.jpg scan_box=166,476,659,814 size=700x480 on=page.jpg
2026-12-03 15:33:21 UTC  CROP  P06 P06_c01.jpg scan_box=1388,730,1598,811 size=700x270
2026-12-03 15:33:21 UTC  CROP  P13 P13_c01.jpg scan_box=1154,1271,1678,1407 size=700x182 on=page.jpg
2026-12-03 15:33:21 UTC  CROP  P14 P14_c01.jpg scan_box=499,1483,777,1574 size=700x229
2026-12-03 15:33:22 UTC  CROP  P14 P14_c02.jpg scan_box=836,1469,1184,1558 size=700x179
2026-12-03 15:33:22 UTC  CROP  P16 P16_c01.jpg scan_box=484,1796,826,1886 size=700x184
2026-12-03 15:33:22 UTC  CROP  P17 P17_c01.jpg scan_box=1233,1784,1334,1847 size=700x437
2026-12-03 15:33:22 UTC  CROP  P20 P20_c01.jpg scan_box=690,1970,1003,2068 size=700x219
2026-12-03 15:33:22 UTC  CROP  P20 P20_c02.jpg scan_box=982,1959,1177,2051 size=700x330
2026-12-03 15:33:23 UTC  CROP  P20 P20_c03.jpg scan_box=776,2055,1163,2153 size=700x177
2026-12-03 15:33:23 UTC  CROP  P21 P21_c01.jpg scan_box=55,1521,400,1735 size=700x434 on=G04
2026-12-03 15:33:23 UTC  CROP  P12 P12_c01.jpg scan_box=284,1360,613,1436 size=700x162 on=G04
2026-12-03 15:35:02 UTC  READINGS  places=10 letters=19 seen_sha256=92460ff8f89cec3320fafef5f21fdb8bd2d433b5f1e62e92342b4edc0ba37832
2026-12-03 15:38:20 UTC  APPLY  places=10 changed=1 page_sha256=26ec78e94fbd71c9d5ac32761ab02d08caa1c96f61cbe1fef084702b6cde0a86 answers_sha256=f39e08e71d6af15d2198fd762e20b38b3f8682f6553fe2f3d7aa9c99b2059bc5 unknown_commands=0
2026-12-03 15:38:20 UTC  DONE  all conditions hold
2026-12-03 16:04:17 UTC  DONE  all conditions hold
```
