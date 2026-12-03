# How the run worked: Q157x1_40_157-1_205

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_40_157-1_205

Page: cote 157-1, scan 205. Written by tools/done.py from out/progress.log, 2026-12-03 16:47:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:37:20 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=30
2026-12-03 16:38:16 UTC  CROP  P01 P01_c01.jpg scan_box=698,25,814,99 size=700x447
2026-12-03 16:38:16 UTC  CROP  P04 P04_c01.jpg scan_box=721,399,1224,495 size=700x134
2026-12-03 16:38:17 UTC  CROP  P05 P05_c01.jpg scan_box=969,230,1331,315 size=700x164
2026-12-03 16:38:17 UTC  CROP  P05 P05_c02.jpg scan_box=329,309,820,418 size=700x155
2026-12-03 16:38:17 UTC  CROP  P15 P15_c01.jpg scan_box=476,1334,861,1485 size=700x275
2026-12-03 16:38:17 UTC  CROP  P15 P15_c02.jpg scan_box=862,1293,1553,1412 size=700x121
2026-12-03 16:38:17 UTC  CROP  P16 P16_c01.jpg scan_box=989,1410,1185,1496 size=700x307
2026-12-03 16:38:17 UTC  CROP  P17 P17_c01.jpg scan_box=256,1494,952,1651 size=700x158
2026-12-03 16:38:18 UTC  CROP  P21 P21_c01.jpg scan_box=241,1799,513,1924 size=700x322
2026-12-03 16:38:18 UTC  CROP  P22 P22_c01.jpg scan_box=543,1817,1116,1992 size=700x214
2026-12-03 16:38:18 UTC  CROP  P22 P22_c02.jpg scan_box=1123,1797,1571,1935 size=700x216
2026-12-03 16:38:18 UTC  CROP  P25 P25_c01.jpg scan_box=1003,2054,1078,2116 size=700x579 on=G04
2026-12-03 16:38:18 UTC  CROP  P26 P26_c01.jpg scan_box=1097,2053,1202,2108 size=700x367 on=G04
2026-12-03 16:38:19 UTC  CROP  P27 P27_c01.jpg scan_box=414,2189,500,2260 size=700x578
2026-12-03 16:38:19 UTC  CROP  P29 P29_c01.jpg scan_box=1385,2118,1463,2187 size=700x619
2026-12-03 16:38:19 UTC  CROP  X01 X01_c01.jpg scan_box=325,807,423,882 size=700x536 on=G02
2026-12-03 16:38:19 UTC  CROP  X02 X02_c01.jpg scan_box=1169,1006,1627,1106 size=700x153 on=G02
2026-12-03 16:38:19 UTC  CROP  X03 X03_c01.jpg scan_box=550,1594,947,1716 size=700x215 on=G03
2026-12-03 16:40:23 UTC  READINGS  places=12 letters=12 seen_sha256=89e05343576bb39c5f51af7f602d2b15158064d9973c86745c539866d625d356
2026-12-03 16:45:49 UTC  APPLY  places=12 changed=12 page_sha256=0395ccc9adcb51bed51912e63036794ce53756c5c848fe0f29a8ee3514635cc3 answers_sha256=85b4c6966c50a9921116978dcf5371ebda54325eba44f634bc648e9d4af2b7e7 unknown_commands=0
2026-12-03 16:45:49 UTC  DONE  all conditions hold
2026-12-03 16:47:23 UTC  APPLY  places=12 changed=12 page_sha256=0395ccc9adcb51bed51912e63036794ce53756c5c848fe0f29a8ee3514635cc3 answers_sha256=85b4c6966c50a9921116978dcf5371ebda54325eba44f634bc648e9d4af2b7e7 unknown_commands=0
2026-12-03 16:47:23 UTC  DONE  all conditions hold
2026-12-03 16:47:50 UTC  DONE  all conditions hold
```
