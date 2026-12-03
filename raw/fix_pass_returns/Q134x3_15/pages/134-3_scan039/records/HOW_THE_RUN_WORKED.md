# How the run worked: Q134x3_15_134-3_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_15_134-3_039

Page: cote 134-3, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:29 UTC  PLACES  places=7 pictures=7 his=0 placed_by_map=26
2026-12-03 15:57:37 UTC  CROP  P01 P01_c01.jpg scan_box=1522,234,1681,293 size=700x260
2026-12-03 15:57:37 UTC  CROP  P01 P01_c02.jpg scan_box=178,285,289,339 size=700x341
2026-12-03 15:57:37 UTC  CROP  P07 P07_c01.jpg scan_box=689,835,811,893 size=700x333
2026-12-03 15:57:37 UTC  CROP  P10 P10_c01.jpg scan_box=659,1052,738,1101 size=700x434
2026-12-03 15:57:37 UTC  CROP  P11 P11_c01.jpg scan_box=263,1100,436,1157 size=700x231
2026-12-03 15:57:38 UTC  CROP  P13 P13_c01.jpg scan_box=621,1102,718,1153 size=700x368
2026-12-03 15:57:38 UTC  CROP  P25 P25_c01.jpg scan_box=1222,1818,1338,1872 size=700x326
2026-12-03 15:57:38 UTC  CROP  P26 P26_c01.jpg scan_box=1232,2069,1472,2141 size=700x210
2026-12-03 15:57:38 UTC  CROP  P21 P21_c01.jpg scan_box=858,1596,953,1691 size=700x700
2026-12-03 15:58:32 UTC  READINGS  places=7 letters=7 seen_sha256=28efd0aa7895bdb9d1f8b4f9fa53fd310a318caf92e0926b3b31eb6e1261d1ba
2026-12-03 15:59:30 UTC  CROP  X01 X01_c01.jpg scan_box=686,1589,810,1651 size=700x350 on=G06
2026-12-03 15:59:30 UTC  CROP  X02 X02_c01.jpg scan_box=755,286,884,335 size=700x266 on=G01
2026-12-03 16:00:39 UTC  APPLY  places=7 changed=8 page_sha256=828ffe8e4d5d36a795f7764e206c56c60521eb427e1e53d951244ad6099b8b58 answers_sha256=f73e85090a1dd7fb7894b2538c87399d3e2678197b0ce379f6e85c5164c3e41c unknown_commands=0
2026-12-03 16:00:40 UTC  DONE  all conditions hold
```
