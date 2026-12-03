# How the run worked: Q157x2_29_157-2_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_29_157-2_147

Page: cote 157-2, scan 147. Written by tools/done.py from out/progress.log, 2026-12-03 16:42:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:38:02 UTC  PLACES  places=6 pictures=7 his=0 placed_by_map=26
2026-12-03 16:39:03 UTC  CROP  P01 P01_c01.jpg scan_box=440,47,714,125 size=700x199
2026-12-03 16:39:03 UTC  CROP  P02 P02_c01.jpg scan_box=533,140,708,216 size=700x304
2026-12-03 16:39:03 UTC  CROP  P07 P07_c01.jpg scan_box=681,417,1152,530 size=700x168
2026-12-03 16:39:04 UTC  CROP  P17 P17_c01.jpg scan_box=269,1512,370,1588 size=700x527
2026-12-03 16:39:04 UTC  CROP  P25 P25_c01.jpg scan_box=821,2184,1139,2262 size=700x172
2026-12-03 16:39:04 UTC  CROP  P26 P26_c01.jpg scan_box=1258,2159,1607,2257 size=700x197
2026-12-03 16:39:39 UTC  CROP  P02 P02_c02.jpg scan_box=458,659,573,722 size=700x383 on=G02
2026-12-03 16:39:40 UTC  CROP  P26 P26_c02.jpg scan_box=1354,2169,1427,2238 size=700x662
2026-12-03 16:39:58 UTC  READINGS  places=6 letters=6 seen_sha256=2bbaeb6e4b0a90d84029cf7d6871e57769e282769b7d509247b96e33f6d73dbd
2026-12-03 16:40:38 UTC  CROP  X01 X01_c01.jpg scan_box=962,528,1040,578 size=700x449 on=G02
2026-12-03 16:41:48 UTC  APPLY  places=6 changed=6 page_sha256=d610ec9dd3f6ae768892e03ce7b3b6bf963373ac362c6ced07557c3710c9f790 answers_sha256=2e0a83dcfc3c0e3007b09d5ae096dcf41ac0c2b876830941ce21f31e8d7a7d23 unknown_commands=0
2026-12-03 16:41:49 UTC  DONE  all conditions hold
2026-12-03 16:42:18 UTC  DONE  all conditions hold
```
