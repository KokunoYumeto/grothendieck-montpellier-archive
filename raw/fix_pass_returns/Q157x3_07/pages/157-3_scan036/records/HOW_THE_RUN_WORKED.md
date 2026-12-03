# How the run worked: Q157x3_07_157-3_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_07_157-3_036

Page: cote 157-3, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 18:33:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 5 |

| decided by | places |
|---|---|
| PAGE | 1 |
| PLAIN | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:27:39 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=6
2026-12-03 18:29:03 UTC  CROP  P02 P02_c01.jpg scan_box=1242,67,1429,136 size=700x258
2026-12-03 18:29:03 UTC  CROP  P03 P03_c01.jpg scan_box=1147,75,1264,132 size=700x341
2026-12-03 18:29:03 UTC  CROP  P04 P04_c01.jpg scan_box=0,1395,449,1477 size=700x128 on=page
2026-12-03 18:29:03 UTC  CROP  P05 P05_c01.jpg scan_box=790,1502,1365,1592 size=700x110 on=page
2026-12-03 18:29:03 UTC  CROP  P05 P05_c02.jpg scan_box=393,1499,905,1603 size=700x142 on=page
2026-12-03 18:29:03 UTC  CROP  P06 P06_c01.jpg scan_box=0,1506,490,1625 size=700x170 on=page
2026-12-03 18:29:04 UTC  CROP  P06 P06_c02.jpg scan_box=805,1566,1369,1629 size=700x78 on=page
2026-12-03 18:30:27 UTC  READINGS  places=5 letters=5 seen_sha256=726f84b07aa434573a5939dbdf43fd4f857ee286f97886c4373fd5ca220dd6eb
2026-12-03 18:31:34 UTC  CROP  X01 X01_c01.jpg scan_box=530,1065,1198,1291 size=700x237 on=page
2026-12-03 18:31:35 UTC  CROP  X02 X02_c01.jpg scan_box=237,1295,890,1418 size=700x132 on=page
2026-12-03 18:33:12 UTC  APPLY  places=5 changed=5 page_sha256=a8e77b2d7f5548d16f38c63f27ffb0e8a6f058e4ce9ce7f7fbe3ee65c28d4c5c answers_sha256=283be76a4661abd0d1cb261ac79132d182ac9be9a7fe02cfe4f5be4bcc5f3c95 unknown_commands=0
2026-12-03 18:33:12 UTC  DONE  all conditions hold
2026-12-03 18:33:33 UTC  DONE  all conditions hold
```
