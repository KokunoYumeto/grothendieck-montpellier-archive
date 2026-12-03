# How the run worked: Q157x5a_14_157-5_595

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_14_157-5_595

Page: cote 157-5, scan 595. Written by tools/done.py from out/progress.log, 2026-12-03 20:22:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:22 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=27
2026-12-03 20:12:44 UTC  CROP  P01 P01_c01.jpg scan_box=848,61,952,155 size=700x633
2026-12-03 20:12:44 UTC  CROP  P02 P02_c01.jpg scan_box=1487,160,1627,238 size=700x390
2026-12-03 20:12:44 UTC  CROP  P03 P03_c01.jpg scan_box=530,206,1192,294 size=700x93
2026-12-03 20:12:44 UTC  CROP  P14 P14_c01.jpg scan_box=784,1115,1228,1240 size=700x197
2026-12-03 20:12:44 UTC  CROP  P18 P18_c01.jpg scan_box=791,1578,1097,1711 size=700x304
2026-12-03 20:12:44 UTC  CROP  P21 P21_c01.jpg scan_box=538,1956,763,2081 size=700x389
2026-12-03 20:12:44 UTC  CROP  P22 P22_c01.jpg scan_box=733,2025,970,2139 size=700x337
2026-12-03 20:12:44 UTC  CROP  P23 P23_c01.jpg scan_box=1241,2012,1545,2128 size=700x267
2026-12-03 20:12:44 UTC  CROP  P24 P24_c01.jpg scan_box=982,2127,1222,2209 size=700x239
2026-12-03 20:12:45 UTC  CROP  P26 P26_c01.jpg scan_box=1159,2208,1491,2321 size=700x238
2026-12-03 20:12:45 UTC  CROP  P20 P20_c01.jpg scan_box=1204,1797,1647,1942 size=700x229 on=G04
2026-12-03 20:12:45 UTC  CROP  P20 P20_c02.jpg scan_box=227,2007,603,2124 size=700x218 on=G04
2026-12-03 20:13:01 UTC  READINGS  places=10 letters=10 seen_sha256=14d5be9604163dfb8c9b79ffbce75f465b329851fde34d9007f7c50baebd77c9
2026-12-03 20:13:08 UTC  CROP  P05 P05_c01.jpg scan_box=396,429,661,570 size=700x372
2026-12-03 20:13:08 UTC  CROP  X01 X01_c01.jpg scan_box=1110,982,1423,1109 size=700x284 on=G02
2026-12-03 20:13:08 UTC  CROP  X02 X02_c01.jpg scan_box=706,1468,1116,1594 size=700x215 on=G03
2026-12-03 20:13:46 UTC  APPLY  places=10 changed=10 page_sha256=8f3b5768a9535a03f606843ef6c76e9d9cb6f0a116890475fec307e4fb679d4e answers_sha256=7d521c2105d507f5119957c67a09d7edf6a9a593cad03b7830cc402c9402edb7 unknown_commands=0
2026-12-03 20:13:46 UTC  DONE  all conditions hold
2026-12-03 20:22:32 UTC  DONE  all conditions hold
```
