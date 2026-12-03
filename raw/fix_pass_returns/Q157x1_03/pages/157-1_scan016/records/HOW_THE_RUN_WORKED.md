# How the run worked: Q157x1_03_157-1_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_03_157-1_016

Page: cote 157-1, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 20:12:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 6 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:06:06 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=10
2026-12-03 20:07:44 UTC  CROP  P01 P01_c01.jpg scan_box=839,70,1063,196 size=700x394
2026-12-03 20:07:45 UTC  CROP  P03 P03_c01.jpg scan_box=249,672,523,771 size=700x253
2026-12-03 20:07:45 UTC  CROP  P04 P04_c01.jpg scan_box=369,752,623,846 size=700x259
2026-12-03 20:07:45 UTC  CROP  P06 P06_c01.jpg scan_box=1206,1362,1538,1457 size=700x200
2026-12-03 20:07:45 UTC  CROP  P07 P07_c01.jpg scan_box=479,1489,611,1598 size=700x578
2026-12-03 20:07:45 UTC  CROP  P07 P07_c02.jpg scan_box=1330,1457,1514,1542 size=700x323
2026-12-03 20:07:45 UTC  CROP  P07 P07_c03.jpg scan_box=430,1607,883,1776 size=700x261
2026-12-03 20:07:45 UTC  CROP  P09 P09_c01.jpg scan_box=1196,1567,1625,1662 size=700x155
2026-12-03 20:07:46 UTC  CROP  X01 X01_c01.jpg scan_box=1445,192,1553,259 size=700x434 on=G01
2026-12-03 20:08:36 UTC  READINGS  places=6 letters=6 seen_sha256=ac9c30f5359137d478a5f1e45dd03a46df5411f428c8d2354ae31dae6f8a7cc7
2026-12-03 20:09:37 UTC  CROP  X02 X02_c01.jpg scan_box=486,2195,918,2299 size=700x169 on=page.jpg
2026-12-03 20:12:03 UTC  APPLY  places=6 changed=8 page_sha256=8ee05ff5632a597017d1a0cf08deceef86c28822faa64ab6a76264983484dc45 answers_sha256=22c60f852cf47fad9f740ae714719cf100eb474d3b45c4ea7b47b0eb6bd0a7fe unknown_commands=0
2026-12-03 20:12:03 UTC  DONE  all conditions hold
2026-12-03 20:12:42 UTC  DONE  all conditions hold
```
