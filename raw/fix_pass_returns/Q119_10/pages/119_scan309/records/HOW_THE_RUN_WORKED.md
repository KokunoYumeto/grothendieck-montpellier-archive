# How the run worked: Q119_10_119_309

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_10_119_309

Page: cote 119, scan 309. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |

Changed without a close-up: P05 (none (G02 x1.00)).

## The log

```
2026-12-03 08:13:37 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=6
2026-12-03 08:14:20 UTC  CROP  P02 P02_c01.jpg scan_box=836,299,1103,390 size=700x239
2026-12-03 08:14:21 UTC  CROP  P04 P04_c01.jpg scan_box=956,467,1155,543 size=700x267
2026-12-03 08:14:21 UTC  CROP  P06 P06_c01.jpg scan_box=664,1266,921,1375 size=700x297
2026-12-03 08:14:21 UTC  CROP  P03 P03_c01.jpg scan_box=678,394,749,468 size=672x700
2026-12-03 08:15:39 UTC  CROP  P04 P04_c02.jpg scan_box=1053,498,1127,531 size=700x312
2026-12-03 08:16:09 UTC  READINGS  places=4 letters=4 seen_sha256=dc9bd6f6e6b8f14ca5b3c42e6002f9c2db7150dcc7d72295cc98a8655a8e2d76
2026-12-03 08:17:31 UTC  CROP  P06 P06_c02.jpg scan_box=664,1266,728,1347 size=553x700
2026-12-03 08:18:18 UTC  APPLY  places=4 changed=4 page_sha256=58044cee52771f6d34cb66f7f955b45160a85de44213de74e91288cfdb8eb9a1 answers_sha256=db5027a16948efcf0f6b022791e482cd986bec762275931d5a81131142b2c940 unknown_commands=0
2026-12-03 08:18:18 UTC  DONE  all conditions hold
2026-12-03 08:25:14 UTC  DONE  all conditions hold
```
