# How the run worked: Q157x5_04_157-5_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_04_157-5_019

Page: cote 157-5, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:51 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=25
2026-12-03 15:19:50 UTC  CROP  P01 P01_c01.jpg scan_box=478,103,814,203 size=700x208
2026-12-03 15:19:50 UTC  CROP  P01 P01_c02.jpg scan_box=973,103,1271,192 size=700x209
2026-12-03 15:19:50 UTC  CROP  P02 P02_c01.jpg scan_box=498,226,1063,390 size=700x203
2026-12-03 15:19:50 UTC  CROP  P03 P03_c01.jpg scan_box=1125,336,1410,391 size=700x135
2026-12-03 15:19:51 UTC  CROP  P05 P05_c01.jpg scan_box=384,476,714,572 size=700x204
2026-12-03 15:19:51 UTC  CROP  P08 P08_c01.jpg scan_box=870,580,1271,682 size=700x178
2026-12-03 15:19:51 UTC  CROP  P17 P17_c01.jpg scan_box=694,1671,903,1790 size=700x399
2026-12-03 15:19:51 UTC  CROP  P19 P19_c01.jpg scan_box=648,1759,999,1850 size=700x181
2026-12-03 15:19:52 UTC  CROP  P20 P20_c01.jpg scan_box=1209,1753,1357,1834 size=700x383
2026-12-03 15:19:52 UTC  CROP  P21 P21_c01.jpg scan_box=325,1856,831,2028 size=700x238
2026-12-03 15:19:52 UTC  CROP  P21 P21_c02.jpg scan_box=877,1858,1212,1998 size=700x293
2026-12-03 15:19:52 UTC  CROP  P24 P24_c01.jpg scan_box=952,1974,1363,2096 size=700x208 on=G06
2026-12-03 15:19:52 UTC  CROP  P26 P26_c01.jpg scan_box=99,757,504,1227 size=603x700 on=G03
2026-12-03 15:21:44 UTC  READINGS  places=12 letters=12 seen_sha256=8ec13294d78b21a88f190db54fa07d50caa5c9772a2fca00e60f86088938c108
2026-12-03 15:22:24 UTC  CROP  P12 P12_c01.jpg scan_box=1257,1101,1479,1166 size=700x205
2026-12-03 15:22:24 UTC  CROP  P19 P19_c02.jpg scan_box=286,1825,562,1899 size=700x188
2026-12-03 15:25:48 UTC  APPLY  places=12 changed=10 page_sha256=0e2c89c1958cd2fd29df33f52c936ae42d9093662b318f3da35ea26d55475c87 answers_sha256=1e87b9af3243e09e6f1ff73fcbdb2d8f545539cb8359de3c71b129fa830553d6 unknown_commands=0
2026-12-03 15:25:48 UTC  DONE  all conditions hold
```
