# How the run worked: Q157x2_46_157-2_228

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_46_157-2_228

Page: cote 157-2, scan 228. Written by tools/done.py from out/progress.log, 2026-12-03 16:59:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:55:58 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=24
2026-12-03 16:56:49 UTC  CROP  P05 P05_c01.jpg scan_box=1024,406,1168,475 size=700x335
2026-12-03 16:56:50 UTC  CROP  P06 P06_c01.jpg scan_box=604,476,872,539 size=700x165
2026-12-03 16:56:50 UTC  CROP  P08 P08_c01.jpg scan_box=250,787,363,850 size=700x390
2026-12-03 16:56:50 UTC  CROP  P09 P09_c01.jpg scan_box=757,768,917,843 size=700x328
2026-12-03 16:56:51 UTC  CROP  P10 P10_c01.jpg scan_box=1273,778,1468,837 size=700x212
2026-12-03 16:56:51 UTC  CROP  P14 P14_c01.jpg scan_box=333,1020,653,1113 size=700x203
2026-12-03 16:56:51 UTC  CROP  P15 P15_c01.jpg scan_box=292,1096,524,1170 size=700x223
2026-12-03 16:56:51 UTC  CROP  P16 P16_c01.jpg scan_box=315,1190,401,1263 size=700x594
2026-12-03 16:56:52 UTC  CROP  P19 P19_c01.jpg scan_box=248,1393,458,1480 size=700x290
2026-12-03 16:56:52 UTC  CROP  P21 P21_c01.jpg scan_box=1213,1501,1294,1558 size=700x493
2026-12-03 16:56:52 UTC  CROP  P22 P22_c01.jpg scan_box=284,1600,571,1658 size=700x141
2026-12-03 16:56:52 UTC  CROP  P24 P24_c01.jpg scan_box=677,2055,776,2145 size=700x636
2026-12-03 16:57:40 UTC  READINGS  places=12 letters=12 seen_sha256=56ca76edbdf74b100e48539fe4fcae246e4309bace7b6e5774fcdaa3cd9b56da
2026-12-03 16:58:38 UTC  CROP  P21 P21_c02.jpg scan_box=1051,1501,1112,1567 size=647x700
2026-12-03 16:59:17 UTC  APPLY  places=12 changed=6 page_sha256=14a9fcb5062e7b7f9d1bf37aed0bb90cbfcb40c4a7a88c566f1c9ed80af06e58 answers_sha256=1ebca2179b7398f861d59a4982db3dec23371009205f57e7be97b1d84c6300de unknown_commands=0
2026-12-03 16:59:17 UTC  DONE  all conditions hold
```
