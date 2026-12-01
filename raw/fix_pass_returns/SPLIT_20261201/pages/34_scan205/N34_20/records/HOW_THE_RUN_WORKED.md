# How the run worked: N34_20_34_205

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_20_34_205

Page: cote 34, scan 205. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:46:19 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=8
2026-12-01 17:47:23 UTC  CROP  P03 P03_c01.jpg scan_box=842,144,956,218 size=700x454
2026-12-01 17:47:23 UTC  CROP  P08 P08_c01.jpg scan_box=1020,209,1203,293 size=700x321
2026-12-01 17:47:23 UTC  CROP  P13 P13_c01.jpg scan_box=928,589,1143,657 size=700x221
2026-12-01 17:47:24 UTC  CROP  P14 P14_c01.jpg scan_box=258,745,591,845 size=700x210
2026-12-01 17:47:24 UTC  CROP  P23 P23_c01.jpg scan_box=186,1904,624,2049 size=700x232
2026-12-01 17:47:24 UTC  CROP  P23 P23_c02.jpg scan_box=721,1908,1318,2045 size=700x161
2026-12-01 17:47:25 UTC  CROP  P23 P23_c03.jpg scan_box=286,2090,695,2181 size=700x156
2026-12-01 17:47:25 UTC  CROP  P23 P23_c04.jpg scan_box=877,2087,1395,2166 size=700x107
2026-12-01 17:48:54 UTC  READINGS  places=5 letters=8 seen_sha256=b3e6134fc41d7a0b200e61c31e5eee0c442044ee5a26ddf742e697675c5ed6ba
2026-12-01 17:51:09 UTC  APPLY  places=5 changed=4 page_sha256=0f3e929aa35d42fd07c560f0db345933d4617f609b6d519c6090e3964386280c answers_sha256=5e11f6101d8bb5078cd9b7ba092fd94f5c423338d0ea1d525bea337744d3e79d unknown_commands=0
2026-12-01 17:51:09 UTC  DONE  all conditions hold
2026-12-01 18:08:58 UTC  DONE  all conditions hold
```
