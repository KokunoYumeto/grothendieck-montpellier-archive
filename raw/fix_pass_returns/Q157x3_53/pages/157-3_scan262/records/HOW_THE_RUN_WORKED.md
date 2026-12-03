# How the run worked: Q157x3_53_157-3_262

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_53_157-3_262

Page: cote 157-3, scan 262. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:16 UTC.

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
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:39:25 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=23
2026-12-03 20:39:41 UTC  CROP  P01 P01_c01.jpg scan_box=1146,146,1405,237 size=700x246
2026-12-03 20:39:41 UTC  CROP  P02 P02_c01.jpg scan_box=610,332,852,446 size=700x330
2026-12-03 20:39:42 UTC  CROP  P06 P06_c01.jpg scan_box=963,704,1282,856 size=700x334
2026-12-03 20:39:42 UTC  CROP  P06 P06_c02.jpg scan_box=1215,740,1580,880 size=700x268
2026-12-03 20:39:42 UTC  CROP  P07 P07_c01.jpg scan_box=724,938,1072,1089 size=700x304
2026-12-03 20:39:42 UTC  CROP  P07 P07_c02.jpg scan_box=1066,890,1585,1112 size=700x299
2026-12-03 20:39:42 UTC  CROP  P08 P08_c01.jpg scan_box=347,1083,664,1220 size=700x303
2026-12-03 20:39:42 UTC  CROP  P10 P10_c01.jpg scan_box=956,1325,1196,1449 size=700x362
2026-12-03 20:39:42 UTC  CROP  P11 P11_c01.jpg scan_box=591,1539,1030,1809 size=700x431
2026-12-03 20:39:42 UTC  CROP  P11 P11_c02.jpg scan_box=1241,1495,1659,1655 size=700x268
2026-12-03 20:39:42 UTC  CROP  P17 P17_c01.jpg scan_box=955,1972,1335,2096 size=700x228
2026-12-03 20:39:54 UTC  CROP  P24 P24_c01.jpg scan_box=48,734,601,1395 size=586x700
2026-12-03 20:40:11 UTC  READINGS  places=9 letters=9 seen_sha256=1389d0b393c70c0bb83a9e6f0bd57c7c7fcfc087b430b0fbd54e37d9a6e2d90b
2026-12-03 20:41:01 UTC  APPLY  places=9 changed=5 page_sha256=7e997003ce7f930cc83e4fea050b1e0b651aaa3782dbbda0d59321efb46c8f44 answers_sha256=65363ce96d1f393c16d7d0b18d1ab3b16f324f0fa958d9beabd88bbf6b2befe0 unknown_commands=0
2026-12-03 20:41:01 UTC  DONE  all conditions hold
2026-12-03 20:44:16 UTC  DONE  all conditions hold
```
