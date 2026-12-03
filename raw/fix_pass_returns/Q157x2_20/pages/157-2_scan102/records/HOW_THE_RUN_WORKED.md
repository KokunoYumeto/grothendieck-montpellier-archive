# How the run worked: Q157x2_20_157-2_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_20_157-2_102

Page: cote 157-2, scan 102. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:43 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=16
2026-12-03 15:43:48 UTC  CROP  P01 P01_c01.jpg scan_box=1347,227,1644,297 size=700x165
2026-12-03 15:43:49 UTC  CROP  P04 P04_c01.jpg scan_box=1222,812,1459,920 size=700x319
2026-12-03 15:43:49 UTC  CROP  P05 P05_c01.jpg scan_box=255,1053,769,1152 size=700x135
2026-12-03 15:43:50 UTC  CROP  P11 P11_c01.jpg scan_box=1052,1473,1466,1537 size=700x108
2026-12-03 15:43:50 UTC  CROP  P11 P11_c02.jpg scan_box=1283,1467,1393,1527 size=700x382
2026-12-03 15:43:51 UTC  CROP  P12 P12_c01.jpg scan_box=1143,1760,1449,1827 size=700x153
2026-12-03 15:43:52 UTC  CROP  P14 P14_c01.jpg scan_box=313,2053,370,2115 size=644x700
2026-12-03 15:43:52 UTC  CROP  P15 P15_c01.jpg scan_box=598,2085,1021,2159 size=700x122
2026-12-03 15:44:45 UTC  CROP  P17 P17_c01.jpg scan_box=7,1021,423,1413 size=700x660 on=page.jpg
2026-12-03 15:45:12 UTC  READINGS  places=7 letters=7 seen_sha256=d4a25dca10a682c571be9839235c200feb41e01415c0716734cf411eba7e7e8b
2026-12-03 15:49:15 UTC  APPLY  places=7 changed=4 page_sha256=47fce869f2341e8440178501d540716e5b875a3d6f05fd8cd16a9bede5d5006a answers_sha256=d5e9d435c4213cf8f60438dc2970b6ffb65dcf00511c6ad35d44d8bf075c6a7f unknown_commands=0
2026-12-03 15:49:15 UTC  DONE  all conditions hold
2026-12-03 15:49:38 UTC  DONE  all conditions hold
```
