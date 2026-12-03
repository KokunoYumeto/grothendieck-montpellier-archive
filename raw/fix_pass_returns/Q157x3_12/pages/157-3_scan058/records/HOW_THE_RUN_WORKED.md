# How the run worked: Q157x3_12_157-3_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_12_157-3_058

Page: cote 157-3, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:42 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=30
2026-12-03 15:40:57 UTC  CROP  P03 P03_c01.jpg scan_box=1193,239,1349,291 size=700x233
2026-12-03 15:40:58 UTC  CROP  P06 P06_c01.jpg scan_box=254,411,358,483 size=700x485
2026-12-03 15:40:58 UTC  CROP  P11 P11_c01.jpg scan_box=745,544,847,592 size=700x329
2026-12-03 15:41:00 UTC  CROP  P15 P15_c01.jpg scan_box=340,1279,558,1336 size=700x183
2026-12-03 15:41:00 UTC  CROP  P17 P17_c01.jpg scan_box=706,1342,824,1387 size=700x267
2026-12-03 15:41:00 UTC  CROP  P19 P19_c01.jpg scan_box=253,1600,343,1662 size=700x482 on=M01
2026-12-03 15:41:01 UTC  CROP  P22 P22_c01.jpg scan_box=1375,1584,1559,1649 size=700x247
2026-12-03 15:41:01 UTC  CROP  P30 P30_c01.jpg scan_box=1144,2218,1359,2321 size=700x335
2026-12-03 15:41:01 UTC  CROP  P31 P31_c01.jpg scan_box=27,1184,646,1571 size=700x438 on=page.jpg
2026-12-03 15:41:02 UTC  CROP  P32 P32_c01.jpg scan_box=36,1511,269,1896 size=424x700
2026-12-03 15:41:02 UTC  CROP  X01 X01_c01.jpg scan_box=1299,317,1489,378 size=700x225 on=G01
2026-12-03 15:42:03 UTC  CROP  X02 X02_c01.jpg scan_box=1025,327,1104,379 size=700x461 on=G01
2026-12-03 15:43:22 UTC  READINGS  places=10 letters=10 seen_sha256=ac4875102d3750da5587da51c4129d72934e9d3e24fa0edd92495cfdce1e83b0
2026-12-03 15:46:19 UTC  APPLY  places=10 changed=10 page_sha256=7fdb2f6ea1618311e2afafa8a799ea62664f7ca7332f611314c64bd0f5e4ba60 answers_sha256=61c0d1ad723aa081f8b1681989f3d3a19f206859c2688b4a377647de9745f8a0 unknown_commands=0
2026-12-03 15:46:19 UTC  DONE  all conditions hold
```
