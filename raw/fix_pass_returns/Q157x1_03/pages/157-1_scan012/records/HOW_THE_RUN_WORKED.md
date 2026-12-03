# How the run worked: Q157x1_03_157-1_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_03_157-1_012

Page: cote 157-1, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 20:12:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:50:20 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=16
2026-12-03 19:51:20 UTC  CROP  P02 P02_c01.jpg scan_box=634,472,747,547 size=700x465
2026-12-03 19:51:21 UTC  CROP  P04 P04_c01.jpg scan_box=613,652,694,724 size=700x622
2026-12-03 19:51:21 UTC  CROP  P05 P05_c01.jpg scan_box=857,618,1150,703 size=700x203
2026-12-03 19:51:21 UTC  CROP  P06 P06_c01.jpg scan_box=1194,589,1421,678 size=700x274
2026-12-03 19:51:21 UTC  CROP  P07 P07_c01.jpg scan_box=207,747,564,850 size=700x202
2026-12-03 19:51:21 UTC  CROP  P09 P09_c01.jpg scan_box=892,993,1193,1104 size=700x258
2026-12-03 19:51:21 UTC  CROP  P09 P09_c02.jpg scan_box=1204,982,1454,1083 size=700x283
2026-12-03 19:51:22 UTC  CROP  P10 P10_c01.jpg scan_box=498,1600,604,1691 size=700x601
2026-12-03 19:51:22 UTC  CROP  P11 P11_c01.jpg scan_box=932,1564,998,1642 size=592x700
2026-12-03 19:51:22 UTC  CROP  P15 P15_c01.jpg scan_box=734,2201,833,2261 size=700x424
2026-12-03 19:51:22 UTC  CROP  P16 P16_c01.jpg scan_box=1150,2259,1292,2327 size=700x335
2026-12-03 19:52:29 UTC  READINGS  places=10 letters=10 seen_sha256=a86785d09365088cf9213a405bd853960955abd2cdfbd75609ade51a6f86e2ba
2026-12-03 19:54:08 UTC  APPLY  places=10 changed=9 page_sha256=0c008ee2dc968ae38a30f5a2a0f8666e4b1c0de48b80995831910eb5d2beb52e answers_sha256=91cc7237b97be228cdcf751a5eba83a46503f908f223659f54d0c260b1ba7963 unknown_commands=0
2026-12-03 19:54:08 UTC  DONE  all conditions hold
2026-12-03 19:58:27 UTC  APPLY  places=10 changed=9 page_sha256=649c7757fecfb2d0cb56d6ffc8b089a659c28a26ae9eae1f138455b3cac86553 answers_sha256=5a12ffa5b471c1099fec3ec62a31b2e94bf6f3bd6d0897adefcb855be79efe0b unknown_commands=0
2026-12-03 19:58:28 UTC  DONE  all conditions hold
2026-12-03 20:12:42 UTC  DONE  all conditions hold
```
