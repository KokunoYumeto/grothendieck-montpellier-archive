# How the run worked: Q157x2_61_157-2_307

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_61_157-2_307

Page: cote 157-2, scan 307. Written by tools/done.py from out/progress.log, 2026-12-03 16:28:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: P01 (none (G01 x1.00)), P07 (none (G03 x0.84)).

## The log

```
2026-12-03 16:08:41 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=16
2026-12-03 16:09:58 UTC  CROP  P04 P04_c01.jpg scan_box=582,483,818,555 size=700x214
2026-12-03 16:09:58 UTC  CROP  P05 P05_c01.jpg scan_box=595,650,1039,721 size=700x112
2026-12-03 16:09:58 UTC  CROP  P05 P05_c02.jpg scan_box=840,718,1115,806 size=700x224
2026-12-03 16:09:59 UTC  CROP  P08 P08_c01.jpg scan_box=1070,886,1281,959 size=700x242
2026-12-03 16:09:59 UTC  CROP  P10 P10_c01.jpg scan_box=276,1152,462,1230 size=700x294
2026-12-03 16:09:59 UTC  CROP  P11 P11_c01.jpg scan_box=685,1255,1000,1404 size=700x331
2026-12-03 16:09:59 UTC  CROP  P11 P11_c02.jpg scan_box=682,1405,988,1573 size=700x384
2026-12-03 16:09:59 UTC  CROP  P12 P12_c01.jpg scan_box=956,1700,1081,1774 size=700x414
2026-12-03 16:10:00 UTC  CROP  P15 P15_c01.jpg scan_box=372,1913,528,1987 size=700x332
2026-12-03 16:10:00 UTC  CROP  P16 P16_c01.jpg scan_box=669,2007,910,2103 size=700x279
2026-12-03 16:10:00 UTC  CROP  P16 P16_c02.jpg scan_box=552,2082,739,2183 size=700x378
2026-12-03 16:10:00 UTC  CROP  P16 P16_c03.jpg scan_box=885,2082,1205,2189 size=700x234
2026-12-03 16:10:00 UTC  CROP  P16 P16_c04.jpg scan_box=680,2206,963,2344 size=700x341
2026-12-03 16:11:41 UTC  READINGS  places=10 letters=10 seen_sha256=c55f1e55c9926498cbd28444700449defe6dd02a4529941327f6f2739d0e3912
2026-12-03 16:16:31 UTC  APPLY  places=10 changed=8 page_sha256=91d0cab0726bb66a596409e95f6d4f060443ddb55b8d4f8eee4526408e59ffbf answers_sha256=c309ec0d78f35fd108162731acd43bac4b8dd819492c244b650b5ca12e0ac08e unknown_commands=0
2026-12-03 16:16:31 UTC  DONE  all conditions hold
2026-12-03 16:28:08 UTC  DONE  all conditions hold
```
