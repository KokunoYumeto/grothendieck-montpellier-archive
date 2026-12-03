# How the run worked: Q83_08_83_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_08_83_011

Page: cote 83, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:41 UTC  PLACES  places=12 pictures=8 his=0 placed_by_map=46
2026-12-03 15:44:42 UTC  CROP  P01 P01_c01.jpg scan_box=746,63,858,168 size=700x656 on=page.jpg
2026-12-03 15:44:43 UTC  CROP  P02 P02_c01.jpg scan_box=832,399,988,474 size=700x337
2026-12-03 15:44:43 UTC  CROP  P06 P06_c01.jpg scan_box=1593,626,1677,682 size=700x467
2026-12-03 15:44:43 UTC  CROP  P07 P07_c01.jpg scan_box=291,830,437,886 size=700x268
2026-12-03 15:44:44 UTC  CROP  P12 P12_c01.jpg scan_box=1408,894,1547,945 size=700x257
2026-12-03 15:44:44 UTC  CROP  P16 P16_c01.jpg scan_box=1474,1051,1541,1109 size=700x606
2026-12-03 15:44:44 UTC  CROP  P17 P17_c01.jpg scan_box=681,1103,784,1153 size=700x340
2026-12-03 15:44:45 UTC  CROP  P20 P20_c01.jpg scan_box=476,1141,633,1208 size=700x299
2026-12-03 15:44:45 UTC  CROP  P22 P22_c01.jpg scan_box=1184,1137,1432,1208 size=700x200
2026-12-03 15:44:45 UTC  CROP  P25 P25_c01.jpg scan_box=1428,1530,1554,1589 size=700x328
2026-12-03 15:44:46 UTC  CROP  P27 P27_c01.jpg scan_box=915,1670,1038,1737 size=700x381
2026-12-03 15:44:46 UTC  CROP  P47 P47_c01.jpg scan_box=17,467,191,576 size=700x439 on=G02
2026-12-03 15:46:02 UTC  READINGS  places=12 letters=12 seen_sha256=9504fba756771295ca30dc611a8e599adde0e44151cf3006eaeca1a961084d12
2026-12-03 15:48:08 UTC  CROP  X01 X01_c01.jpg scan_box=947,1578,1054,1636 size=700x379 on=G07
2026-12-03 15:48:08 UTC  CROP  X02 X02_c01.jpg scan_box=322,1731,417,1787 size=700x413 on=G07
2026-12-03 15:49:38 UTC  APPLY  places=12 changed=12 page_sha256=397f714202313a89f8a7c82cdc6b8d68b620631afffe502bbc8ea7f023668864 answers_sha256=1991b08ae4326478ca94d2e61d851a1b647574ce759a87d95fa981faff7c6108 unknown_commands=0
2026-12-03 15:49:39 UTC  DONE  all conditions hold
2026-12-03 15:50:17 UTC  DONE  all conditions hold
```
