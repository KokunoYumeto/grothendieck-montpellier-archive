# How the run worked: Q157x4_01_157-4_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_01_157-4_002

Page: cote 157-4, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:52 UTC  PLACES  places=8 pictures=1 his=0 placed_by_map=9
2026-12-03 15:47:47 UTC  CROP  P02 P02_c01.jpg scan_box=896,200,1121,275 size=700x233
2026-12-03 15:47:47 UTC  CROP  P03 P03_c01.jpg scan_box=1198,177,1406,259 size=700x276
2026-12-03 15:47:47 UTC  CROP  P04 P04_c01.jpg scan_box=684,453,866,525 size=700x277
2026-12-03 15:47:48 UTC  CROP  P05 P05_c01.jpg scan_box=908,426,969,511 size=502x700
2026-12-03 15:47:48 UTC  CROP  P05 P05_c02.jpg scan_box=978,435,1037,500 size=635x700
2026-12-03 15:47:48 UTC  CROP  P05 P05_c03.jpg scan_box=1049,451,1105,502 size=700x638
2026-12-03 15:47:48 UTC  CROP  P06 P06_c01.jpg scan_box=684,521,779,605 size=700x619
2026-12-03 15:47:49 UTC  CROP  P07 P07_c01.jpg scan_box=940,530,979,571 size=666x700
2026-12-03 15:47:49 UTC  CROP  P08 P08_c01.jpg scan_box=1002,516,1192,582 size=700x243
2026-12-03 15:47:49 UTC  CROP  P09 P09_c01.jpg scan_box=1317,509,1383,574 size=700x689
2026-12-03 15:49:08 UTC  READINGS  places=8 letters=8 seen_sha256=fa74b78521104dcafc2cffb006e80e3f7d8826750e56a5c02fad8184136f8c60
2026-12-03 15:50:55 UTC  APPLY  places=8 changed=6 page_sha256=da1f51d9de378a18263fe918e495ecd7bd4ad05481bd14a607c4b5839cbc9bd0 answers_sha256=233562474a2e4b4bd91d28e4f6dade453e59361a29b766c8be5d732d3606ae7f unknown_commands=0
2026-12-03 15:50:55 UTC  DONE  all conditions hold
```
