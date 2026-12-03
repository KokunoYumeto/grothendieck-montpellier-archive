# How the run worked: Q84_09_84_168

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_09_84_168

Page: cote 84, scan 168. Written by tools/done.py from out/progress.log, 2026-12-03 08:45:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:42:39 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 08:43:40 UTC  CROP  P01 P01_c01.jpg scan_box=497,400,881,616 size=700x394
2026-12-03 08:43:41 UTC  CROP  P01 P01_c02.jpg scan_box=897,395,1162,513 size=700x312
2026-12-03 08:43:41 UTC  CROP  P01 P01_c03.jpg scan_box=1362,1001,1661,1146 size=700x339
2026-12-03 08:44:16 UTC  READINGS  places=1 letters=2 seen_sha256=d3ab1b63a0af8a76a7ae3b424a4700ab49ef47b1c76ee981fc3ff880758a1e5a
2026-12-03 08:45:31 UTC  APPLY  places=1 changed=1 page_sha256=5a26a73a123c8895b4b8271ea120cde5dd6e3a9c4e820054b93d75cd1ccd839f answers_sha256=8e30c089d9935b1d4dbebb5c7d2c75bf54f1f8a48909fe7c633e307a6eef6f81 unknown_commands=1
2026-12-03 08:45:31 UTC  DONE  all conditions hold
2026-12-03 08:45:50 UTC  APPLY  places=1 changed=1 page_sha256=3b4e30b01fb2148af8feabc1b3f54e07e61da7992aceef146a1186a55dbb00fd answers_sha256=14e68274ccbce710ef4a676159326f16a1a18c01ed310437af4dfa82460ac4f1 unknown_commands=0
2026-12-03 08:45:51 UTC  DONE  all conditions hold
```
