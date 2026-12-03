# How the run worked: Q157x4_11_157-4_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_11_157-4_055

Page: cote 157-4, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:13:30 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=25
2026-12-03 17:14:21 UTC  CROP  P01 P01_c01.jpg scan_box=217,137,340,195 size=700x330
2026-12-03 17:14:22 UTC  CROP  P05 P05_c01.jpg scan_box=813,293,1074,399 size=700x284
2026-12-03 17:14:22 UTC  CROP  P05 P05_c02.jpg scan_box=1027,189,1177,276 size=700x406
2026-12-03 17:14:22 UTC  CROP  P06 P06_c01.jpg scan_box=215,454,348,512 size=700x305
2026-12-03 17:14:22 UTC  CROP  P07 P07_c01.jpg scan_box=476,401,649,461 size=700x243
2026-12-03 17:14:22 UTC  CROP  P13 P13_c01.jpg scan_box=1120,1109,1549,1204 size=700x155
2026-12-03 17:14:22 UTC  CROP  P16 P16_c01.jpg scan_box=1107,1504,1255,1573 size=700x326
2026-12-03 17:14:23 UTC  CROP  P19 P19_c01.jpg scan_box=1203,1702,1535,1785 size=700x175 on=G04
2026-12-03 17:14:23 UTC  CROP  P20 P20_c01.jpg scan_box=810,1789,1192,1909 size=700x220
2026-12-03 17:14:23 UTC  CROP  P23 P23_c01.jpg scan_box=1330,1941,1511,2011 size=700x271
2026-12-03 17:14:23 UTC  CROP  P24 P24_c01.jpg scan_box=1487,2006,1613,2074 size=700x378
2026-12-03 17:14:23 UTC  CROP  X01 X01_c01.jpg scan_box=775,1469,862,1519 size=700x402 on=G03
2026-12-03 17:15:13 UTC  CROP  P05 P05_c03.jpg scan_box=841,300,913,349 size=700x476
2026-12-03 17:15:26 UTC  READINGS  places=10 letters=10 seen_sha256=65d25ee41116f380a4097ba595e8dbb16452b897563122ef2453c2fcf46317e0
2026-12-03 17:16:47 UTC  CROP  X02 X02_c01.jpg scan_box=736,499,1044,594 size=700x216 on=G02
2026-12-03 17:16:47 UTC  CROP  X03 X03_c01.jpg scan_box=1304,2169,1397,2221 size=700x391 on=G04
2026-12-03 17:17:48 UTC  APPLY  places=10 changed=11 page_sha256=66cffe99c4ecd2d6bc7570a3d6fe466afabe7e75a3f725ae1682bd2b7b7739f4 answers_sha256=964cd2aa744a435ea5bd0d99b8cf942761709f794aa033d4d9b179290e47bb11 unknown_commands=0
2026-12-03 17:17:48 UTC  DONE  all conditions hold
2026-12-03 17:20:57 UTC  DONE  all conditions hold
```
