# How the run worked: Q157x2_88_157-2_438

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_88_157-2_438

Page: cote 157-2, scan 438. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:47 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=16
2026-12-03 15:20:59 UTC  CROP  P01 P01_c01.jpg scan_box=694,40,877,166 size=700x482
2026-12-03 15:20:59 UTC  CROP  P02 P02_c01.jpg scan_box=350,169,447,239 size=700x505
2026-12-03 15:21:00 UTC  CROP  P03 P03_c01.jpg scan_box=462,225,679,335 size=700x355
2026-12-03 15:21:00 UTC  CROP  P05 P05_c01.jpg scan_box=360,689,1136,797 size=700x97
2026-12-03 15:21:00 UTC  CROP  P07 P07_c01.jpg scan_box=197,1112,485,1205 size=700x226
2026-12-03 15:21:01 UTC  CROP  P08 P08_c01.jpg scan_box=684,1079,949,1164 size=700x225
2026-12-03 15:21:01 UTC  CROP  P09 P09_c01.jpg scan_box=945,1124,1198,1236 size=700x310
2026-12-03 15:21:01 UTC  CROP  P13 P13_c01.jpg scan_box=1022,1582,1129,1673 size=700x595
2026-12-03 15:21:01 UTC  CROP  P14 P14_c01.jpg scan_box=714,1775,998,1891 size=700x286
2026-12-03 15:21:02 UTC  CROP  P16 P16_c01.jpg scan_box=597,2125,728,2227 size=700x545
2026-12-03 15:21:02 UTC  CROP  P16 P16_c02.jpg scan_box=763,2210,965,2331 size=700x419
2026-12-03 15:21:02 UTC  CROP  X01 X01_c01.jpg scan_box=697,815,954,1077 size=687x700 on=G02
2026-12-03 15:22:53 UTC  READINGS  places=10 letters=10 seen_sha256=7ff041e4c0426086b26161b9563d9da6065dcbbdd693d20aa00eeabe53a67f5b
2026-12-03 15:24:01 UTC  CROP  P03 P03_c02.jpg scan_box=828,389,953,474 size=700x476
2026-12-03 15:25:40 UTC  APPLY  places=10 changed=10 page_sha256=0d6c2a5f796f7fa48e48a1f83c3f02b32da2bb4d3bcc2b2f5dc57ec06956f5b7 answers_sha256=db8327d2199ce93c03cf77184c1157ba73f08c929d1e2ba0fe1ad0b3b50f2d94 unknown_commands=0
2026-12-03 15:25:40 UTC  DONE  all conditions hold
```
