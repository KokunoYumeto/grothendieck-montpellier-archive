# How the run worked: Q134x2_03_134-2_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_03_134-2_140

Page: cote 134-2, scan 140. Written by tools/done.py from out/progress.log, 2026-12-03 08:37:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:29:23 UTC  PLACES  places=1 pictures=2 his=0 placed_by_map=2
2026-12-03 08:29:45 UTC  CROP  P01 P01_c01.jpg scan_box=339,1013,416,1080 size=700x609
2026-12-03 08:30:39 UTC  READINGS  places=1 letters=1 seen_sha256=313fdb26c4b485b2fb87c2e6395ef6b1ae57faffe8a492749944be7b3348783c
2026-12-03 08:32:06 UTC  APPLY  places=1 changed=1 page_sha256=963ce8ef6835030057fa2e49d1399bc28dab1051e6492d4cf6af42f0a2214c5e answers_sha256=8bda886eebe1f5a72a5db5252cab3dc1328266e3ead10f839053981877b9230b unknown_commands=0
2026-12-03 08:32:06 UTC  DONE  all conditions hold
2026-12-03 08:37:26 UTC  DONE  all conditions hold
```
