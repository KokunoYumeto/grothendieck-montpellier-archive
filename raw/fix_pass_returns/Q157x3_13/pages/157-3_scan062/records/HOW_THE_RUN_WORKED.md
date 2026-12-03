# How the run worked: Q157x3_13_157-3_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_13_157-3_062

Page: cote 157-3, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:30 UTC  PLACES  places=10 pictures=8 his=0 placed_by_map=31
2026-12-03 15:19:31 UTC  CROP  P01 P01_c01.jpg scan_box=263,227,536,303 size=700x195
2026-12-03 15:19:31 UTC  CROP  P01 P01_c02.jpg scan_box=1255,211,1529,286 size=700x192
2026-12-03 15:19:32 UTC  CROP  P02 P02_c01.jpg scan_box=617,393,687,447 size=700x540
2026-12-03 15:19:32 UTC  CROP  P03 P03_c01.jpg scan_box=570,481,633,519 size=700x422
2026-12-03 15:19:32 UTC  CROP  P14 P14_c01.jpg scan_box=386,902,522,953 size=700x262
2026-12-03 15:19:32 UTC  CROP  P24 P24_c01.jpg scan_box=523,1778,679,1834 size=700x251
2026-12-03 15:19:32 UTC  CROP  P29 P29_c01.jpg scan_box=988,2078,1072,2117 size=700x325
2026-12-03 15:19:33 UTC  CROP  P32 P32_c01.jpg scan_box=35,299,475,610 size=700x495 on=page.jpg
2026-12-03 15:19:33 UTC  CROP  P32 P32_c02.jpg scan_box=27,374,534,782 size=700x563 on=page.jpg
2026-12-03 15:19:33 UTC  CROP  P33 P33_c01.jpg scan_box=11,1184,284,1776 size=323x700
2026-12-03 15:19:33 UTC  CROP  P34 P34_c01.jpg scan_box=1102,1436,1639,1601 size=700x215 on=G03
2026-12-03 15:19:33 UTC  CROP  P35 P35_c01.jpg scan_box=43,2085,399,2345 size=700x511 on=page.jpg
2026-12-03 15:20:40 UTC  REFUSED  readings.py: out/seen.tsv has no full row (what the ink shows, and your reading) for: P01, P02, P03, P14, P24, P29, P32, P33, P34, P35. Write those rows, then run this again.
2026-12-03 15:21:09 UTC  READINGS  places=10 letters=10 seen_sha256=9f9899af10bd8c92ea5ab55281689fce67d0aab749805d0f0a03709431edcb53
2026-12-03 15:25:59 UTC  APPLY  places=10 changed=6 page_sha256=c938b81f9496cc1b21fe555917445975553e0e83066dbd72b18e0df768c6b8fb answers_sha256=5ba22d0a879f682298303b2e2ddeadfaea3f623207172812b4d4b7076382a9d0 unknown_commands=0
2026-12-03 15:26:00 UTC  DONE  all conditions hold
```
