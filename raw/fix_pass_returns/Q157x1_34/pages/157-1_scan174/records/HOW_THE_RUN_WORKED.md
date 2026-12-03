# How the run worked: Q157x1_34_157-1_174

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_34_157-1_174

Page: cote 157-1, scan 174. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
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
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P11 (none (G05 x0.74)).

## The log

```
2026-12-03 15:36:17 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=18
2026-12-03 15:37:54 UTC  CROP  P02 P02_c01.jpg scan_box=963,46,1131,145 size=700x413
2026-12-03 15:37:55 UTC  CROP  P03 P03_c01.jpg scan_box=448,422,557,502 size=700x514
2026-12-03 15:37:55 UTC  CROP  P04 P04_c01.jpg scan_box=1294,391,1510,492 size=700x327
2026-12-03 15:37:55 UTC  CROP  P06 P06_c01.jpg scan_box=325,618,1083,710 size=700x85
2026-12-03 15:37:55 UTC  CROP  P10 P10_c01.jpg scan_box=621,1356,814,1502 size=700x530
2026-12-03 15:37:56 UTC  CROP  P10 P10_c02.jpg scan_box=825,1336,1113,1485 size=700x362
2026-12-03 15:37:56 UTC  CROP  P12 P12_c01.jpg scan_box=962,1447,1401,1559 size=700x179
2026-12-03 15:37:56 UTC  CROP  P13 P13_c01.jpg scan_box=236,1601,678,1733 size=700x209
2026-12-03 15:37:56 UTC  CROP  P14 P14_c01.jpg scan_box=1277,1490,1641,1618 size=700x246
2026-12-03 15:37:57 UTC  CROP  P15 P15_c01.jpg scan_box=440,1806,683,1924 size=700x340
2026-12-03 15:37:57 UTC  CROP  P15 P15_c02.jpg scan_box=801,1776,1088,1942 size=700x405
2026-12-03 15:37:57 UTC  CROP  P15 P15_c03.jpg scan_box=1055,1752,1323,1864 size=700x293
2026-12-03 15:39:17 UTC  CROP  P10 P10_c03.jpg scan_box=1110,1293,1327,1383 size=700x290
2026-12-03 15:39:34 UTC  READINGS  places=10 letters=10 seen_sha256=f7e01ddd2ae67c94092e0c42dc65012da861c0e802221a5f791d7a7c2bd6bc01
2026-12-03 15:41:30 UTC  APPLY  places=10 changed=8 page_sha256=2b66f65fc644d53c1c535890464fa07601a7a50b9527e3f9038a805e6755a3cb answers_sha256=b1a8ce8d8d72956459039f7ba67b262d0bb40e0063b56ecfb28d97712615af74 unknown_commands=0
2026-12-03 15:41:30 UTC  DONE  all conditions hold
2026-12-03 15:58:58 UTC  DONE  all conditions hold
```
