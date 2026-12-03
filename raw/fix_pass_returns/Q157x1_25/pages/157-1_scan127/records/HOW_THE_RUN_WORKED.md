# How the run worked: Q157x1_25_157-1_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_25_157-1_127

Page: cote 157-1, scan 127. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:48 UTC  PLACES  places=5 pictures=6 his=0 placed_by_map=14
2026-12-03 15:39:21 UTC  CROP  P03 P03_c01.jpg scan_box=253,277,311,308 size=700x374
2026-12-03 15:39:21 UTC  CROP  P04 P04_c01.jpg scan_box=367,363,415,393 size=700x438
2026-12-03 15:39:21 UTC  CROP  P05 P05_c01.jpg scan_box=1299,109,1359,156 size=700x548 on=G01
2026-12-03 15:39:22 UTC  CROP  P05 P05_c02.jpg scan_box=1135,107,1194,154 size=700x558 on=G01
2026-12-03 15:39:22 UTC  CROP  P06 P06_c01.jpg scan_box=1050,529,1209,580 size=700x225
2026-12-03 15:39:22 UTC  CROP  P14 P14_c01.jpg scan_box=694,1636,1370,1840 size=700x211 on=page.jpg
2026-12-03 15:39:53 UTC  READINGS  places=5 letters=5 seen_sha256=87d4f63851b3d83fe5a79003cb6d6d19d5ca9b98e00c07bae5a50991521e751b
2026-12-03 15:40:00 UTC  CROP  P06 P06_c02.jpg scan_box=1003,533,1080,582 size=700x445
2026-12-03 15:40:43 UTC  APPLY  places=5 changed=4 page_sha256=8aab1a49acfa50526e982628c85a8d40dced38b673698dd173ebf3324691cb76 answers_sha256=518ed78f276ac9ec600a22c55b1a139c0ff6c05d0efbda0c167e47c67dff0690 unknown_commands=0
2026-12-03 15:40:43 UTC  DONE  all conditions hold
2026-12-03 15:46:16 UTC  DONE  all conditions hold
```
