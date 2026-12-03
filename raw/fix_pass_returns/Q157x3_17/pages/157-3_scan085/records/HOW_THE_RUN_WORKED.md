# How the run worked: Q157x3_17_157-3_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_17_157-3_085

Page: cote 157-3, scan 85. Written by tools/done.py from out/progress.log, 2026-12-03 18:40:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:21:49 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=11
2026-12-03 18:23:15 UTC  CROP  P01 P01_c01.jpg scan_box=689,34,767,98 size=700x574
2026-12-03 18:23:15 UTC  CROP  P02 P02_c01.jpg scan_box=551,200,832,294 size=700x234
2026-12-03 18:23:16 UTC  CROP  P03 P03_c01.jpg scan_box=1144,548,1334,637 size=700x328
2026-12-03 18:23:16 UTC  CROP  P06 P06_c01.jpg scan_box=498,813,762,912 size=700x262
2026-12-03 18:23:17 UTC  CROP  P07 P07_c01.jpg scan_box=584,908,834,1026 size=700x330
2026-12-03 18:23:17 UTC  CROP  P08 P08_c01.jpg scan_box=760,1029,893,1098 size=700x363
2026-12-03 18:23:17 UTC  CROP  P09 P09_c01.jpg scan_box=285,1499,369,1564 size=700x542
2026-12-03 18:23:18 UTC  CROP  P11 P11_c01.jpg scan_box=887,2177,1154,2274 size=700x254
2026-12-03 18:23:18 UTC  CROP  P11 P11_c02.jpg scan_box=828,2263,1159,2357 size=700x199
2026-12-03 18:23:19 UTC  CROP  P11 P11_c03.jpg scan_box=1268,2217,1456,2341 size=700x462
2026-12-03 18:23:19 UTC  CROP  X01 X01_c01.jpg scan_box=1055,673,1161,762 size=700x588 on=G02
2026-12-03 18:23:19 UTC  CROP  X02 X02_c01.jpg scan_box=1303,648,1454,753 size=700x487 on=G02
2026-12-03 18:23:20 UTC  CROP  X03 X03_c01.jpg scan_box=613,1876,924,1988 size=700x252 on=G04
2026-12-03 18:24:40 UTC  READINGS  places=8 letters=8 seen_sha256=a886fb496a6aada715c4c0e58b5ba5a5170ea44818d3087b6b4c7bc811e98a9f
2026-12-03 18:26:45 UTC  CROP  X04 X04_c01.jpg scan_box=688,575,793,667 size=700x613 on=G02
2026-12-03 18:28:18 UTC  APPLY  places=8 changed=12 page_sha256=bf9353eba813d2ebd22b1271419999f1509699320cfe2d5597da078d37bea1eb answers_sha256=e6b28c9910e1134a2f8b551234a7424455b1a208289ae7c75453194bafc1be01 unknown_commands=0
2026-12-03 18:28:18 UTC  DONE  all conditions hold
2026-12-03 18:36:44 UTC  APPLY  places=8 changed=11 page_sha256=3b9a3a8d15265d000dc2168a9073abb53c160bed32b47b85ea3579f066108c7d answers_sha256=e6b28c9910e1134a2f8b551234a7424455b1a208289ae7c75453194bafc1be01 unknown_commands=0
2026-12-03 18:36:44 UTC  DONE  all conditions hold
2026-12-03 18:40:49 UTC  DONE  all conditions hold
```
