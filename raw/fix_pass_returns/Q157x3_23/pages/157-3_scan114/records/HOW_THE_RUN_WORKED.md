# How the run worked: Q157x3_23_157-3_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_23_157-3_114

Page: cote 157-3, scan 114. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:00 UTC.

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
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:03:50 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=20
2026-12-03 17:04:35 UTC  CROP  P01 P01_c01.jpg scan_box=216,96,380,161 size=700x277
2026-12-03 17:04:35 UTC  CROP  P02 P02_c01.jpg scan_box=1343,233,1453,295 size=700x395
2026-12-03 17:04:35 UTC  CROP  P03 P03_c01.jpg scan_box=721,492,806,577 size=700x700
2026-12-03 17:04:36 UTC  CROP  P05 P05_c01.jpg scan_box=431,791,659,895 size=700x319
2026-12-03 17:04:36 UTC  CROP  P07 P07_c01.jpg scan_box=1010,1130,1155,1222 size=700x444
2026-12-03 17:04:36 UTC  CROP  P08 P08_c01.jpg scan_box=636,1325,819,1399 size=700x283
2026-12-03 17:04:37 UTC  CROP  P11 P11_c01.jpg scan_box=1449,1450,1531,1530 size=700x683
2026-12-03 17:04:37 UTC  CROP  P17 P17_c01.jpg scan_box=636,2042,802,2142 size=700x422
2026-12-03 17:04:37 UTC  CROP  P19 P19_c01.jpg scan_box=663,2103,835,2213 size=700x448
2026-12-03 17:04:38 UTC  CROP  P20 P20_c01.jpg scan_box=1168,2252,1412,2343 size=700x261
2026-12-03 17:04:38 UTC  CROP  P20 P20_c02.jpg scan_box=666,2218,795,2289 size=700x385
2026-12-03 17:04:38 UTC  CROP  X01 X01_c01.jpg scan_box=1520,745,1604,815 size=700x583 on=G03
2026-12-03 17:04:39 UTC  CROP  X02 X02_c01.jpg scan_box=1351,1227,1434,1278 size=700x430 on=G04
2026-12-03 17:05:36 UTC  READINGS  places=10 letters=10 seen_sha256=0bc827db6128b0d8b7ef8351493c4372a35907695e9b88bb7b05facd52ad7bd8
2026-12-03 17:07:40 UTC  APPLY  places=10 changed=12 page_sha256=798833aebbe6275d75833e62559ff06ed109678bfe92301296855c81012f4c9d answers_sha256=38d3e68aee11f2fd84b151962f4e3eb7e8bc138e967c84619bba553cf5d9c4b2 unknown_commands=0
2026-12-03 17:07:41 UTC  DONE  all conditions hold
2026-12-03 17:18:00 UTC  DONE  all conditions hold
```
