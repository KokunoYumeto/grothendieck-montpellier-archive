# How the run worked: Q157x1_42_157-1_215

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_42_157-1_215

Page: cote 157-1, scan 215. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:59 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=18
2026-12-03 16:08:13 UTC  CROP  P02 P02_c01.jpg scan_box=1437,206,1606,305 size=700x410
2026-12-03 16:08:14 UTC  CROP  P03 P03_c01.jpg scan_box=208,497,456,604 size=700x302
2026-12-03 16:08:14 UTC  CROP  P04 P04_c01.jpg scan_box=713,710,849,786 size=700x391
2026-12-03 16:08:14 UTC  CROP  P05 P05_c01.jpg scan_box=1428,685,1547,754 size=700x406
2026-12-03 16:08:14 UTC  CROP  P06 P06_c01.jpg scan_box=920,800,1012,859 size=700x449
2026-12-03 16:08:15 UTC  CROP  P07 P07_c01.jpg scan_box=552,890,1025,998 size=700x160
2026-12-03 16:08:15 UTC  CROP  P07 P07_c02.jpg scan_box=554,996,1062,1134 size=700x190
2026-12-03 16:08:15 UTC  CROP  P12 P12_c01.jpg scan_box=599,1838,872,1931 size=700x238
2026-12-03 16:08:15 UTC  CROP  P12 P12_c02.jpg scan_box=999,1818,1313,1909 size=700x203
2026-12-03 16:08:16 UTC  CROP  P13 P13_c01.jpg scan_box=238,1960,393,2034 size=700x334
2026-12-03 16:09:58 UTC  READINGS  places=8 letters=8 seen_sha256=d364faf4ca6b91e2082a7647b8290dcf16625e744cd6a97e7be65cae0c23d4ff
2026-12-03 16:11:16 UTC  CROP  P03 P03_c02.jpg scan_box=1469,351,1664,423 size=700x258
2026-12-03 16:11:16 UTC  CROP  X01 X01_c01.jpg scan_box=355,1502,450,1560 size=700x427 on=G03
2026-12-03 16:11:16 UTC  CROP  X02 X02_c01.jpg scan_box=724,2046,820,2115 size=700x503 on=G04
2026-12-03 16:11:17 UTC  CROP  X03 X03_c01.jpg scan_box=1370,2221,1494,2301 size=700x452 on=G04
2026-12-03 16:12:59 UTC  CROP  X04 X04_c01.jpg scan_box=1140,1209,1360,1308 size=700x315 on=G03
2026-12-03 16:17:41 UTC  APPLY  places=8 changed=9 page_sha256=1cd95390a82df8d947d6858f453f03df267aaa8fce5ec7fa1faf2b12b184b7ab answers_sha256=5aafb9ee90567c9d4c566ca76d2a1dedc9753e9fba8f7fe556974ccd6796a392 unknown_commands=0
2026-12-03 16:17:42 UTC  DONE  all conditions hold
2026-12-03 16:24:22 UTC  DONE  all conditions hold
```
