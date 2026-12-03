# How the run worked: Q157x2_72_157-2_358

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_72_157-2_358

Page: cote 157-2, scan 358. Written by tools/done.py from out/progress.log, 2026-12-03 16:50:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:24:56 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=21
2026-12-03 16:26:02 UTC  CROP  P01 P01_c01.jpg scan_box=414,112,563,205 size=700x437
2026-12-03 16:26:02 UTC  CROP  P01 P01_c02.jpg scan_box=645,106,1025,204 size=700x181
2026-12-03 16:26:03 UTC  CROP  P02 P02_c01.jpg scan_box=203,235,523,335 size=700x219 on=page.jpg
2026-12-03 16:26:03 UTC  CROP  P03 P03_c01.jpg scan_box=403,270,712,355 size=700x193
2026-12-03 16:26:03 UTC  CROP  P05 P05_c01.jpg scan_box=743,383,836,432 size=700x369
2026-12-03 16:26:03 UTC  CROP  P07 P07_c01.jpg scan_box=791,534,1550,648 size=700x105
2026-12-03 16:26:03 UTC  CROP  P08 P08_c01.jpg scan_box=762,654,845,724 size=700x590
2026-12-03 16:26:03 UTC  CROP  P13 P13_c01.jpg scan_box=1200,772,1329,823 size=700x277
2026-12-03 16:26:04 UTC  CROP  P16 P16_c01.jpg scan_box=949,1358,1038,1430 size=700x566
2026-12-03 16:26:04 UTC  CROP  P19 P19_c01.jpg scan_box=500,1726,678,1817 size=700x358
2026-12-03 16:26:04 UTC  CROP  X01 X01_c01.jpg scan_box=1107,1075,1304,1147 size=700x256 on=G03
2026-12-03 16:26:17 UTC  CROP  P13 P13_c02.jpg scan_box=1203,812,1322,866 size=700x318
2026-12-03 16:26:59 UTC  READINGS  places=9 letters=9 seen_sha256=bd7cc6322ded4d16a3ebe6dd3299fcc723cd9379b0aff6970646707a4a486a1a
2026-12-03 16:29:40 UTC  APPLY  places=9 changed=7 page_sha256=f7f86a02e93f311ad79830704147f7131ef1bc6d0c7060c716782625ddd81dd1 answers_sha256=542c93793aff27c9e6972fffb4ffa06aed894f9f3aba46939cc6243d09ab952c unknown_commands=0
2026-12-03 16:29:40 UTC  DONE  all conditions hold
2026-12-03 16:50:05 UTC  DONE  all conditions hold
```
