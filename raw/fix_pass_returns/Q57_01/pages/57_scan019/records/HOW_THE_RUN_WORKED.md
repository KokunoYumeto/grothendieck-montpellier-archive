# How the run worked: Q57_01_57_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_01_57_019

Page: cote 57, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:21 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=8
2026-12-03 15:41:56 UTC  CROP  P01 P01_c01.jpg scan_box=498,82,774,164 size=700x208
2026-12-03 15:41:56 UTC  CROP  P02 P02_c01.jpg scan_box=772,307,996,445 size=700x431
2026-12-03 15:41:56 UTC  CROP  P02 P02_c02.jpg scan_box=1327,269,1541,435 size=700x543
2026-12-03 15:41:56 UTC  CROP  P03 P03_c01.jpg scan_box=355,432,484,539 size=700x581
2026-12-03 15:41:57 UTC  CROP  P03 P03_c02.jpg scan_box=724,424,893,533 size=700x451
2026-12-03 15:41:57 UTC  CROP  P04 P04_c01.jpg scan_box=305,691,932,924 size=700x260
2026-12-03 15:41:57 UTC  CROP  P04 P04_c02.jpg scan_box=906,673,1449,944 size=700x349
2026-12-03 15:41:57 UTC  CROP  P05 P05_c01.jpg scan_box=470,1101,1037,1251 size=700x185
2026-12-03 15:41:58 UTC  CROP  P06 P06_c01.jpg scan_box=482,1312,591,1443 size=582x700
2026-12-03 15:41:58 UTC  CROP  P07 P07_c01.jpg scan_box=498,1569,811,1746 size=700x396
2026-12-03 15:41:59 UTC  CROP  P07 P07_c02.jpg scan_box=941,1576,1572,1976 size=700x444
2026-12-03 15:41:59 UTC  CROP  P08 P08_c01.jpg scan_box=381,2056,528,2209 size=673x700
2026-12-03 15:42:00 UTC  CROP  P09 P09_c01.jpg scan_box=1459,15,1719,288 size=667x700 on=page.jpg
2026-12-03 15:44:18 UTC  READINGS  places=9 letters=18 seen_sha256=74c96eb3485da7ee029685595517340159cbdeb21ee39d665849c112c0b62e92
2026-12-03 15:52:17 UTC  APPLY  places=9 changed=6 page_sha256=08ccec9385acd7941282b1f113a39c2284b26d60e7a6232d96f5a9f30677381a answers_sha256=cb5ff76ce2f0b2f0f101d53b938fcb784abf9baa62e64598e503c979fe044742 unknown_commands=0
2026-12-03 15:52:17 UTC  DONE  all conditions hold
2026-12-03 16:02:27 UTC  DONE  all conditions hold
```
