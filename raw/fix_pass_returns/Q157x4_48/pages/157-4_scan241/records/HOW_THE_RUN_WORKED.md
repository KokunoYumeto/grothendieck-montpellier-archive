# How the run worked: Q157x4_48_157-4_241

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_48_157-4_241

Page: cote 157-4, scan 241. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:45 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=19
2026-12-03 15:28:24 UTC  CROP  P02 P02_c01.jpg scan_box=1083,49,1482,185 size=700x239
2026-12-03 15:28:25 UTC  CROP  P06 P06_c01.jpg scan_box=596,655,784,737 size=700x305
2026-12-03 15:28:25 UTC  CROP  P14 P14_c01.jpg scan_box=355,1259,683,1356 size=700x207 on=M01
2026-12-03 15:28:25 UTC  CROP  P15 P15_c01.jpg scan_box=1155,1220,1472,1346 size=700x278
2026-12-03 15:28:25 UTC  CROP  P16 P16_c01.jpg scan_box=349,1441,701,1646 size=700x408
2026-12-03 15:28:26 UTC  CROP  P17 P17_c01.jpg scan_box=783,1438,1246,1579 size=700x213
2026-12-03 15:28:26 UTC  CROP  P18 P18_c01.jpg scan_box=496,1789,570,1934 size=357x700
2026-12-03 15:28:26 UTC  CROP  P20 P20_c01.jpg scan_box=17,1078,343,1393 size=700x676
2026-12-03 15:30:04 UTC  READINGS  places=8 letters=8 seen_sha256=b085160855fbccb4a3b1fb10270a37ef55768e4caaed68d331d447aeaa21b21e
2026-12-03 15:32:04 UTC  CROP  P16 P16_c02.jpg scan_box=1329,1311,1629,1447 size=700x317
2026-12-03 15:33:16 UTC  APPLY  places=8 changed=7 page_sha256=b81621f2613d81e072658d5cb716c6c02f56ecc9a599dca85df79fe52043420f answers_sha256=591887121fb57cce26eb2b03c6067073b6a58e542d02b84733bba7562bd0a16e unknown_commands=0
2026-12-03 15:33:16 UTC  DONE  all conditions hold
```
