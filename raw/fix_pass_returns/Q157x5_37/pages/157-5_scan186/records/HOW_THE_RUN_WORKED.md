# How the run worked: Q157x5_37_157-5_186

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_37_157-5_186

Page: cote 157-5, scan 186. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:42:49 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-03 20:42:57 UTC  CROP  P03 P03_c01.jpg scan_box=972,489,1224,630 size=700x392
2026-12-03 20:42:57 UTC  CROP  P05 P05_c01.jpg scan_box=222,892,733,1027 size=700x185
2026-12-03 20:42:57 UTC  CROP  P06 P06_c01.jpg scan_box=1408,1018,1676,1157 size=700x363
2026-12-03 20:42:58 UTC  CROP  P07 P07_c01.jpg scan_box=572,1160,848,1304 size=700x365
2026-12-03 20:42:58 UTC  CROP  P09 P09_c01.jpg scan_box=280,1395,515,1544 size=700x444
2026-12-03 20:42:58 UTC  CROP  P12 P12_c01.jpg scan_box=781,1524,1291,1704 size=700x247
2026-12-03 20:42:58 UTC  CROP  P12 P12_c02.jpg scan_box=1239,1499,1676,1694 size=700x312
2026-12-03 20:42:58 UTC  CROP  P13 P13_c01.jpg scan_box=284,1741,562,1837 size=700x242
2026-12-03 20:42:58 UTC  CROP  P15 P15_c01.jpg scan_box=373,2218,726,2339 size=700x240
2026-12-03 20:42:58 UTC  CROP  P15 P15_c02.jpg scan_box=1038,2168,1458,2298 size=700x217
2026-12-03 20:43:08 UTC  CROP  P11 P11_c01.jpg scan_box=715,1453,1235,1569 size=700x156
2026-12-03 20:43:09 UTC  CROP  P14 P14_c01.jpg scan_box=298,1889,780,2000 size=700x161
2026-12-03 20:43:09 UTC  CROP  P04 P04_c01.jpg scan_box=424,586,900,730 size=700x212
2026-12-03 20:43:18 UTC  READINGS  places=8 letters=8 seen_sha256=a13af976146f1cd58d69b32cc413b960e7d28e9c2f213dadc492feb9052fa073
2026-12-03 20:43:27 UTC  CROP  X01 X01_c01.jpg scan_box=195,79,1570,335 size=700x130 on=page.jpg
2026-12-03 20:43:27 UTC  CROP  X02 X02_c01.jpg scan_box=655,1972,1510,2153 size=700x148 on=G04
2026-12-03 20:43:54 UTC  APPLY-STOPPED  row P06: the choice is 'C'; write a letter of out/readings.tsv for this place (A), mine or open.
2026-12-03 20:43:59 UTC  APPLY  places=8 changed=7 page_sha256=3e6e01bb668994fa814155064543ed9c792e283ea7efdcd6162fa6b12bff012d answers_sha256=1c7b26fe51ef60db846099b221ccafbe07768656d28483b2f6796aca44ae6324 unknown_commands=0
2026-12-03 20:43:59 UTC  DONE  all conditions hold
2026-12-03 20:47:56 UTC  DONE  all conditions hold
```
