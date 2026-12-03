# How the run worked: Q157x2_85_157-2_423

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_85_157-2_423

Page: cote 157-2, scan 423. Written by tools/done.py from out/progress.log, 2026-12-03 18:15:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:45 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=30
2026-12-03 18:11:16 UTC  CROP  P01 P01_c01.jpg scan_box=470,298,525,368 size=550x700
2026-12-03 18:11:16 UTC  CROP  P01 P01_c02.jpg scan_box=809,298,919,360 size=700x395
2026-12-03 18:11:16 UTC  CROP  P04 P04_c01.jpg scan_box=1040,360,1237,431 size=700x252
2026-12-03 18:11:17 UTC  CROP  P05 P05_c01.jpg scan_box=330,492,504,556 size=700x257
2026-12-03 18:11:17 UTC  CROP  P06 P06_c01.jpg scan_box=750,462,869,529 size=700x394
2026-12-03 18:11:17 UTC  CROP  P09 P09_c01.jpg scan_box=1505,523,1610,605 size=700x547
2026-12-03 18:11:17 UTC  CROP  P13 P13_c01.jpg scan_box=1093,963,1295,1084 size=700x419
2026-12-03 18:11:18 UTC  CROP  P15 P15_c01.jpg scan_box=924,1432,1046,1513 size=700x465
2026-12-03 18:11:18 UTC  CROP  P22 P22_c01.jpg scan_box=489,2127,603,2205 size=700x479
2026-12-03 18:11:18 UTC  CROP  P24 P24_c01.jpg scan_box=611,2083,1050,2171 size=700x140
2026-12-03 18:11:18 UTC  CROP  P27 P27_c01.jpg scan_box=956,2163,1041,2239 size=700x626
2026-12-03 18:11:18 UTC  CROP  P29 P29_c01.jpg scan_box=569,2266,655,2330 size=700x521
2026-12-03 18:12:32 UTC  READINGS  places=11 letters=11 seen_sha256=8cf95d11966a11513ccd55a1dec08fae2aec45390fe113e51b7a12f4abd5233f
2026-12-03 18:13:53 UTC  CROP  P24 P24_c02.jpg scan_box=699,2077,1013,2131 size=700x120
2026-12-03 18:15:19 UTC  APPLY  places=11 changed=8 page_sha256=6e709f0c6247d3bb14fea685d17cc78482f1e2109234e15c6217d36210b1f6d0 answers_sha256=dd5c45b13d0a9101bb35c05517e9be0f442be24c5a33b20fecf32c68d9420a32 unknown_commands=0
2026-12-03 18:15:19 UTC  DONE  all conditions hold
```
