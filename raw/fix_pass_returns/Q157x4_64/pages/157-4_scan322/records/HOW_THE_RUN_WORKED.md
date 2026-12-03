# How the run worked: Q157x4_64_157-4_322

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_64_157-4_322

Page: cote 157-4, scan 322. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:48 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=15
2026-12-03 15:59:01 UTC  CROP  P01 P01_c01.jpg scan_box=271,241,370,319 size=700x552
2026-12-03 15:59:01 UTC  CROP  P01 P01_c02.jpg scan_box=559,190,1096,296 size=700x138
2026-12-03 15:59:02 UTC  CROP  P03 P03_c01.jpg scan_box=442,505,990,650 size=700x185
2026-12-03 15:59:02 UTC  CROP  P03 P03_c02.jpg scan_box=984,435,1543,604 size=700x212
2026-12-03 15:59:02 UTC  CROP  P07 P07_c01.jpg scan_box=453,837,590,927 size=700x460
2026-12-03 15:59:02 UTC  CROP  P12 P12_c01.jpg scan_box=1438,1125,1648,1260 size=700x450
2026-12-03 15:59:03 UTC  CROP  P14 P14_c01.jpg scan_box=1208,1428,1594,1560 size=700x239
2026-12-03 15:59:03 UTC  CROP  P14 P14_c02.jpg scan_box=497,1830,1022,1975 size=700x193
2026-12-03 15:59:03 UTC  CROP  P14 P14_c03.jpg scan_box=1068,2106,1555,2215 size=700x157
2026-12-03 15:59:03 UTC  CROP  P15 P15_c01.jpg scan_box=1071,2194,1379,2297 size=700x234
2026-12-03 16:00:09 UTC  READINGS  places=6 letters=6 seen_sha256=d1e75b6ff72ef8801fdd3a7239b71b7b114cd14582105e4797149cb0fbcdf57c
2026-12-03 16:02:11 UTC  CROP  X01 X01_c01.jpg scan_box=1485,1048,1645,1139 size=700x398 on=G02
2026-12-03 16:04:49 UTC  APPLY  places=6 changed=4 page_sha256=38bc6e9ad369d284583ad20749440267257092e5462c4764c0e74dacc8a9d650 answers_sha256=a2c7a46f915bfe48ad498dc0a699d9f0dd2f730f6e358af5301268aba17e8480 unknown_commands=0
2026-12-03 16:04:49 UTC  DONE  all conditions hold
2026-12-03 16:12:10 UTC  DONE  all conditions hold
```
