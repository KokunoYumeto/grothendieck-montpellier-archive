# How the run worked: Q157x2_70_157-2_349

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_70_157-2_349

Page: cote 157-2, scan 349. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:31 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=35
2026-12-03 15:22:29 UTC  CROP  P01 P01_c01.jpg scan_box=253,120,451,183 size=700x223
2026-12-03 15:22:30 UTC  CROP  P07 P07_c01.jpg scan_box=757,300,984,376 size=700x234
2026-12-03 15:22:30 UTC  CROP  P14 P14_c01.jpg scan_box=1163,696,1621,819 size=700x188
2026-12-03 15:22:30 UTC  CROP  P14 P14_c02.jpg scan_box=245,844,720,955 size=700x164
2026-12-03 15:22:31 UTC  CROP  P16 P16_c01.jpg scan_box=927,903,1062,1006 size=700x534
2026-12-03 15:22:31 UTC  CROP  P17 P17_c01.jpg scan_box=796,1009,878,1103 size=611x700
2026-12-03 15:22:31 UTC  CROP  P18 P18_c01.jpg scan_box=1263,999,1609,1090 size=700x184
2026-12-03 15:22:31 UTC  CROP  P22 P22_c01.jpg scan_box=899,1207,1027,1286 size=700x432
2026-12-03 15:22:31 UTC  CROP  P26 P26_c01.jpg scan_box=870,1474,1158,1565 size=700x221
2026-12-03 15:22:32 UTC  CROP  P29 P29_c01.jpg scan_box=1371,1811,1448,1887 size=700x691
2026-12-03 15:23:14 UTC  READINGS  places=9 letters=9 seen_sha256=49b335639bc32166d62e61d1817c575b07d2f7cd61d313546009a1070185b197
2026-12-03 15:24:52 UTC  APPLY  places=9 changed=6 page_sha256=952e1c6062d8c719537fe0f01ce10369cfcc9f270be84cef305e388f33948387 answers_sha256=8a332edbe31e95a5d7fbf4e07d5d7a6954b878d44a84e27893d3e8d983751b63 unknown_commands=0
2026-12-03 15:24:52 UTC  DONE  all conditions hold
```
