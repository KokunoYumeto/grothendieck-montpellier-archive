# How the run worked: Q156x4s_02_156-4_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_02_156-4_018

Page: cote 156-4, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 15:47:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: P05 (none (G02 x0.96)).

## The log

```
2026-12-02 15:39:01 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=16
2026-12-02 15:40:22 UTC  CROP  P02 P02_c01.jpg scan_box=1208,311,1275,428 size=401x700
2026-12-02 15:40:22 UTC  CROP  P03 P03_c01.jpg scan_box=804,503,1050,663 size=700x455
2026-12-02 15:40:22 UTC  CROP  P04 P04_c01.jpg scan_box=434,594,845,703 size=700x186
2026-12-02 15:40:22 UTC  CROP  P07 P07_c01.jpg scan_box=279,830,549,986 size=700x404
2026-12-02 15:40:23 UTC  CROP  P08 P08_c01.jpg scan_box=830,1010,962,1086 size=700x403
2026-12-02 15:40:23 UTC  CROP  P09 P09_c01.jpg scan_box=1043,1010,1261,1109 size=700x318
2026-12-02 15:40:23 UTC  CROP  P10 P10_c01.jpg scan_box=268,1495,443,1606 size=700x444
2026-12-02 15:40:23 UTC  CROP  P12 P12_c01.jpg scan_box=601,1499,750,1585 size=700x404
2026-12-02 15:40:23 UTC  CROP  P13 P13_c01.jpg scan_box=1417,1436,1577,1519 size=700x363
2026-12-02 15:40:23 UTC  CROP  P15 P15_c01.jpg scan_box=554,2048,746,2128 size=700x292
2026-12-02 15:40:24 UTC  CROP  P16 P16_c01.jpg scan_box=950,1985,1213,2086 size=700x269
2026-12-02 15:40:24 UTC  CROP  P17 P17_c01.jpg scan_box=634,0,1484,598 size=700x492 on=page.jpg
2026-12-02 15:40:24 UTC  CROP  P18 P18_c01.jpg scan_box=17,610,570,1065 size=700x576
2026-12-02 15:40:24 UTC  CROP  X01 X01_c01.jpg scan_box=1444,2020,1600,2090 size=700x314 on=G05
2026-12-02 15:43:28 UTC  READINGS  places=14 letters=17 seen_sha256=583973d15894171c2306aa0df77eda11ac7c5be6781f2f8807f3bb800fb7e46a
2026-12-02 15:43:43 UTC  CROP  P03 P03_c02.jpg scan_box=1050,514,1411,647 size=700x258
2026-12-02 15:43:43 UTC  CROP  X02 X02_c01.jpg scan_box=215,2033,275,2197 size=256x700 on=page.jpg
2026-12-02 15:47:20 UTC  APPLY  places=14 changed=9 page_sha256=78b13bad9fbccf22cd14fb7f968086a2e7e025467bac5789888c1e8754d83371 answers_sha256=07d094538403e9a66ab5e15d07a4fa60b32c89ff3de8534425b9389d5c7ec8ef unknown_commands=0
2026-12-02 15:47:20 UTC  DONE  all conditions hold
```
