# How the run worked: Q157x3_13_157-3_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_13_157-3_063

Page: cote 157-3, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:01 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=22
2026-12-03 15:27:11 UTC  CROP  P06 P06_c01.jpg scan_box=582,481,700,529 size=700x285
2026-12-03 15:27:12 UTC  CROP  P10 P10_c01.jpg scan_box=903,932,1223,1005 size=700x160
2026-12-03 15:27:12 UTC  CROP  P15 P15_c01.jpg scan_box=1518,1371,1602,1462 size=646x700 on=G04
2026-12-03 15:27:12 UTC  CROP  P18 P18_c01.jpg scan_box=705,1579,991,1664 size=700x208
2026-12-03 15:27:13 UTC  CROP  P19 P19_c01.jpg scan_box=1484,1622,1662,1721 size=700x389
2026-12-03 15:27:13 UTC  CROP  P19 P19_c02.jpg scan_box=268,1722,533,1817 size=700x251
2026-12-03 15:27:13 UTC  CROP  P20 P20_c01.jpg scan_box=762,1772,1007,1899 size=700x363
2026-12-03 15:27:14 UTC  CROP  P24 P24_c01.jpg scan_box=23,733,383,1140 size=619x700 on=page.jpg
2026-12-03 15:27:14 UTC  CROP  P26 P26_c01.jpg scan_box=15,2017,531,2352 size=700x454 on=page.jpg
2026-12-03 15:27:14 UTC  CROP  P27 P27_c01.jpg scan_box=550,1861,891,2021 size=700x328 on=G05
2026-12-03 15:27:14 UTC  CROP  P28 P28_c01.jpg scan_box=1059,2077,1607,2248 size=700x218 on=G05
2026-12-03 15:28:19 UTC  CROP  P18 P18_c02.jpg scan_box=496,1574,974,1687 size=700x165
2026-12-03 15:29:47 UTC  READINGS  places=10 letters=10 seen_sha256=895888536a16bcb0f2efc9e408bd53d810dff5dafedf6ead7c194985bd331bb4
2026-12-03 15:32:20 UTC  CROP  X01 X01_c01.jpg scan_box=493,1565,1194,1667 size=700x102 on=G04
2026-12-03 15:32:20 UTC  CROP  P13 P13_c01.jpg scan_box=862,1235,1014,1310 size=700x345 on=G04
2026-12-03 15:34:41 UTC  APPLY  places=10 changed=9 page_sha256=82e1d2e691f6760c6a7e28db38f888409f4ca06990831f954ef4ae1d0a31b18e answers_sha256=f9a2466973cc68052f83a141c457d652613debfaa9436d4dfdec993e9b7e0bc8 unknown_commands=0
2026-12-03 15:34:42 UTC  DONE  all conditions hold
```
