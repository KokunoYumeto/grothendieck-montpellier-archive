# How the run worked: Q157x1_46_157-1_233

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_46_157-1_233

Page: cote 157-1, scan 233. Written by tools/done.py from out/progress.log, 2026-12-03 16:30:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:58 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=21
2026-12-03 16:01:56 UTC  CROP  P01 P01_c01.jpg scan_box=632,81,774,155 size=700x365
2026-12-03 16:01:56 UTC  CROP  P03 P03_c01.jpg scan_box=848,421,1254,506 size=700x147
2026-12-03 16:01:56 UTC  CROP  P06 P06_c01.jpg scan_box=406,757,978,867 size=700x135
2026-12-03 16:01:56 UTC  CROP  P08 P08_c01.jpg scan_box=1053,898,1612,1034 size=700x170
2026-12-03 16:01:57 UTC  CROP  P10 P10_c01.jpg scan_box=1105,1043,1628,1143 size=700x134
2026-12-03 16:01:57 UTC  CROP  P11 P11_c01.jpg scan_box=983,1108,1135,1192 size=700x387
2026-12-03 16:01:57 UTC  CROP  P12 P12_c01.jpg scan_box=231,1174,517,1318 size=700x352
2026-12-03 16:01:57 UTC  CROP  P15 P15_c01.jpg scan_box=826,1304,1242,1424 size=700x202
2026-12-03 16:01:58 UTC  CROP  P17 P17_c01.jpg scan_box=977,1800,1098,1918 size=700x683
2026-12-03 16:01:58 UTC  CROP  P18 P18_c01.jpg scan_box=257,2130,509,2218 size=700x244
2026-12-03 16:03:06 UTC  READINGS  places=10 letters=10 seen_sha256=2b7eebf3e7f03c5e5903eeec9270fc8ef810b9bb73a6e1db385aeee5891ca611
2026-12-03 16:04:46 UTC  CROP  P12 P12_c02.jpg scan_box=1558,1092,1647,1194 size=611x700
2026-12-03 16:04:47 UTC  CROP  X01 X01_c01.jpg scan_box=271,1189,536,1265 size=700x201 on=G03
2026-12-03 16:04:47 UTC  CROP  X02 X02_c01.jpg scan_box=1250,1465,1517,1564 size=700x260 on=G03
2026-12-03 16:06:41 UTC  APPLY  places=10 changed=9 page_sha256=951b611aeea9b80c0703ba0dc10cd1339913c51b6f204a875410d3abf646791a answers_sha256=1d609eccf39848a6c32f6a8534079f82fe3d05eefd293e367a7827ead274f8bf unknown_commands=0
2026-12-03 16:06:41 UTC  DONE  all conditions hold
2026-12-03 16:30:37 UTC  DONE  all conditions hold
```
