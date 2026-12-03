# How the run worked: Q157x4_53_157-4_268

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_53_157-4_268

Page: cote 157-4, scan 268. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:15:38 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=10
2026-12-03 16:17:47 UTC  CROP  P02 P02_c01.jpg scan_box=1036,50,1384,184 size=700x270
2026-12-03 16:17:47 UTC  CROP  P03 P03_c01.jpg scan_box=1224,161,1406,245 size=700x323
2026-12-03 16:17:48 UTC  CROP  P04 P04_c01.jpg scan_box=426,455,612,536 size=700x305
2026-12-03 16:17:48 UTC  CROP  P04 P04_c02.jpg scan_box=637,373,938,437 size=700x149
2026-12-03 16:17:49 UTC  CROP  P05 P05_c01.jpg scan_box=781,827,1130,918 size=700x183
2026-12-03 16:17:49 UTC  CROP  P06 P06_c01.jpg scan_box=692,932,879,1029 size=700x363
2026-12-03 16:17:50 UTC  CROP  P08 P08_c01.jpg scan_box=1215,859,1514,950 size=700x213
2026-12-03 16:17:50 UTC  CROP  P10 P10_c01.jpg scan_box=455,1486,1028,1617 size=700x160
2026-12-03 16:17:50 UTC  CROP  P10 P10_c02.jpg scan_box=351,1638,1144,1817 size=700x158
2026-12-03 16:17:51 UTC  CROP  P11 P11_c01.jpg scan_box=1178,379,1502,682 size=700x655 on=G02
2026-12-03 16:20:14 UTC  READINGS  places=8 letters=8 seen_sha256=106c4d19a1c91694b907f1ed8fd75a1668d67af66e500ed10ebc53b4b1e718c8
2026-12-03 16:22:34 UTC  CROP  P11 P11_c02.jpg scan_box=649,38,836,118 size=700x299 on=G02
2026-12-03 16:22:34 UTC  CROP  X01 X01_c01.jpg scan_box=802,973,1007,1057 size=700x287 on=G03
2026-12-03 16:26:24 UTC  APPLY  places=8 changed=7 page_sha256=f366751598b8f6ac6ce1013c518700e319cd9d59b253022772b39b3840650306 answers_sha256=e15a9d0a4190301229abe8319c0a8bfe0fa32ad11b00ef34825f9d0eea26dfb9 unknown_commands=0
2026-12-03 16:26:24 UTC  DONE  all conditions hold
2026-12-03 16:29:23 UTC  DONE  all conditions hold
```
