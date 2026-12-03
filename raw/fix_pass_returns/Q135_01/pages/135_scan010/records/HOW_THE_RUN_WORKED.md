# How the run worked: Q135_01_135_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_01_135_010

Page: cote 135, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 08:45:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 5 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:36:06 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=19
2026-12-03 08:37:34 UTC  CROP  P01 P01_c01.jpg scan_box=679,16,880,126 size=700x383
2026-12-03 08:37:34 UTC  CROP  P02 P02_c01.jpg scan_box=650,273,741,355 size=700x631
2026-12-03 08:37:34 UTC  CROP  P03 P03_c01.jpg scan_box=1090,252,1218,369 size=700x640
2026-12-03 08:37:34 UTC  CROP  P04 P04_c01.jpg scan_box=648,356,935,496 size=700x341
2026-12-03 08:37:34 UTC  CROP  P05 P05_c01.jpg scan_box=1180,349,1396,453 size=700x337
2026-12-03 08:37:34 UTC  CROP  P06 P06_c01.jpg scan_box=258,575,501,646 size=700x205
2026-12-03 08:37:34 UTC  CROP  P06 P06_c02.jpg scan_box=531,578,1042,650 size=700x99
2026-12-03 08:37:34 UTC  CROP  P08 P08_c01.jpg scan_box=901,937,1129,1026 size=700x273
2026-12-03 08:37:35 UTC  CROP  P09 P09_c01.jpg scan_box=1216,945,1499,1022 size=700x190
2026-12-03 08:37:35 UTC  CROP  P10 P10_c01.jpg scan_box=670,1181,896,1255 size=700x229
2026-12-03 08:37:35 UTC  CROP  P15 P15_c01.jpg scan_box=763,1845,834,1920 size=663x700
2026-12-03 08:37:35 UTC  CROP  P16 P16_c01.jpg scan_box=1173,1851,1327,1923 size=700x327
2026-12-03 08:37:35 UTC  CROP  P17 P17_c01.jpg scan_box=657,1934,1260,2040 size=700x123
2026-12-03 08:37:35 UTC  CROP  P18 P18_c01.jpg scan_box=1384,1939,1502,2017 size=700x463
2026-12-03 08:37:35 UTC  CROP  P20 P20_c01.jpg scan_box=87,155,355,255 size=700x261 on=page.jpg
2026-12-03 08:37:36 UTC  CROP  P20 P20_c02.jpg scan_box=199,255,571,367 size=700x211 on=page.jpg
2026-12-03 08:39:16 UTC  READINGS  places=14 letters=28 seen_sha256=39ff1fe9e426c64ac1bfd992f417bff6ecd81bda0b02978cd58ce361491952a9
2026-12-03 08:41:13 UTC  CROP  X01 X01_c01.jpg scan_box=1077,2121,1187,2175 size=700x344 on=G06
2026-12-03 08:43:30 UTC  APPLY  places=14 changed=11 page_sha256=29165a8762c517b47d6b80f1e0793840ebe6d2fecc535c110e5663849250cb3e answers_sha256=5d97d5e34d58a60259fc58c0527a660aa4fd42bdbc88fda8c84282cf9c3c33b9 unknown_commands=0
2026-12-03 08:43:30 UTC  DONE  all conditions hold
2026-12-03 08:45:12 UTC  DONE  all conditions hold
```
