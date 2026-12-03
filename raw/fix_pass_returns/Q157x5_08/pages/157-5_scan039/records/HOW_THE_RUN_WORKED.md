# How the run worked: Q157x5_08_157-5_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_08_157-5_039

Page: cote 157-5, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 18:15:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:11:18 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=24
2026-12-03 18:12:08 UTC  CROP  P01 P01_c01.jpg scan_box=733,86,841,167 size=700x525
2026-12-03 18:12:08 UTC  CROP  P01 P01_c02.jpg scan_box=899,305,1008,408 size=700x661
2026-12-03 18:12:08 UTC  CROP  P02 P02_c01.jpg scan_box=824,672,958,759 size=700x454
2026-12-03 18:12:08 UTC  CROP  P03 P03_c01.jpg scan_box=1503,719,1631,807 size=700x481
2026-12-03 18:12:09 UTC  CROP  P04 P04_c01.jpg scan_box=488,952,716,1071 size=700x365
2026-12-03 18:12:09 UTC  CROP  P07 P07_c01.jpg scan_box=1284,1143,1470,1228 size=700x320
2026-12-03 18:12:09 UTC  CROP  P13 P13_c01.jpg scan_box=636,1388,962,1493 size=700x225
2026-12-03 18:12:48 UTC  CROP  P01 P01_c03.jpg scan_box=923,598,1051,702 size=700x569 on=page.jpg
2026-12-03 18:13:27 UTC  READINGS  places=6 letters=6 seen_sha256=50d1b8748779619aae07d1ebaeaa77251dac30b49de993628a1f442d402efbc6
2026-12-03 18:15:33 UTC  APPLY  places=6 changed=5 page_sha256=2cfaa847d8359006cea8231472abbe9f51a55d9332ab0563c26680278f7c1c5b answers_sha256=d0934ffebdcdfe68e0d1a43076144ee963071ef82b6288bcac0e1d1574f16e05 unknown_commands=0
2026-12-03 18:15:33 UTC  DONE  all conditions hold
```
