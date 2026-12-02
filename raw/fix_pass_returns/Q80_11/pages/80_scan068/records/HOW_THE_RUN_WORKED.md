# How the run worked: Q80_11_80_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_11_80_068

Page: cote 80, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 12:38:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:06 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=15
2026-12-02 12:31:54 UTC  CROP  P02 P02_c01.jpg scan_box=1036,63,1134,168 size=653x700
2026-12-02 12:31:54 UTC  CROP  P04 P04_c01.jpg scan_box=311,290,457,368 size=700x374
2026-12-02 12:31:54 UTC  CROP  P05 P05_c01.jpg scan_box=558,365,715,472 size=700x477
2026-12-02 12:31:55 UTC  CROP  P13 P13_c01.jpg scan_box=1413,715,1651,811 size=700x282
2026-12-02 12:31:55 UTC  CROP  P14 P14_c01.jpg scan_box=1373,793,1580,875 size=700x277
2026-12-02 12:31:55 UTC  CROP  P15 P15_c01.jpg scan_box=1077,931,1402,1048 size=700x252
2026-12-02 12:33:03 UTC  READINGS  places=6 letters=11 seen_sha256=cc9a63be6eb889f170e1051632c8e8505df382abb7ec19eb9953a7e14961906f
2026-12-02 12:36:40 UTC  APPLY  places=6 changed=4 page_sha256=284b912491496de179f504bee5c4bf64a808d5f15160f6814a16e486a084b3a6 answers_sha256=f430dcadcb59315ae20ff44a8e7292c00702c6ebfb6d7573c4e72b284e0b9bd9 unknown_commands=0
2026-12-02 12:36:40 UTC  DONE  all conditions hold
2026-12-02 12:38:16 UTC  DONE  all conditions hold
```
