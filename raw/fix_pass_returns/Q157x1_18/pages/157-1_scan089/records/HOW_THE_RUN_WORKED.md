# How the run worked: Q157x1_18_157-1_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_18_157-1_089

Page: cote 157-1, scan 89. Written by tools/done.py from out/progress.log, 2026-12-03 18:43:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:39:38 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=13
2026-12-03 18:40:10 UTC  CROP  P01 P01_c01.jpg scan_box=648,148,709,217 size=619x700
2026-12-03 18:40:10 UTC  CROP  P01 P01_c02.jpg scan_box=653,230,713,295 size=646x700
2026-12-03 18:40:10 UTC  CROP  P03 P03_c01.jpg scan_box=1268,314,1634,430 size=700x222
2026-12-03 18:40:11 UTC  CROP  P06 P06_c01.jpg scan_box=807,807,1296,905 size=700x140
2026-12-03 18:40:11 UTC  CROP  P25 P25_c01.jpg scan_box=1156,1386,1271,1493 size=700x651
2026-12-03 18:40:11 UTC  CROP  P29 P29_c01.jpg scan_box=1510,1706,1586,1792 size=619x700
2026-12-03 18:40:11 UTC  CROP  P31 P31_c01.jpg scan_box=306,1964,569,2053 size=700x237
2026-12-03 18:40:57 UTC  READINGS  places=6 letters=6 seen_sha256=25a41a483e06d6626c99298667757bc02e07afc5b262988c92b950d0b55f650e
2026-12-03 18:42:12 UTC  CROP  X01 X01_c01.jpg scan_box=1428,706,1665,796 size=700x266 on=G03
2026-12-03 18:43:00 UTC  APPLY  places=6 changed=4 page_sha256=dc014be8c4f4fda6ff8be6562a814cf726f9b0261daa945d0c9cd36e8d2598dc answers_sha256=7bd28c622cceab9d700482fb7b54444e55c737ecaf5968eea8f8abf18200657b unknown_commands=0
2026-12-03 18:43:00 UTC  DONE  all conditions hold
```
