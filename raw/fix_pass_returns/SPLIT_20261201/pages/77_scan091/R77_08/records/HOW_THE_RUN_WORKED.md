# How the run worked: R77_08_77_091

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R77_08_77_091

Page: cote 77, scan 91. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:49:44 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=9
2026-12-01 17:50:45 UTC  CROP  P01 P01_c01.jpg scan_box=471,199,888,280 size=700x136
2026-12-01 17:50:45 UTC  CROP  P02 P02_c01.jpg scan_box=265,297,546,390 size=700x232
2026-12-01 17:50:45 UTC  CROP  P06 P06_c01.jpg scan_box=573,1326,994,1550 size=700x372
2026-12-01 17:50:45 UTC  CROP  P08 P08_c01.jpg scan_box=548,1661,958,1862 size=700x343
2026-12-01 17:50:46 UTC  CROP  P10 P10_c01.jpg scan_box=752,2110,1040,2192 size=700x199
2026-12-01 17:50:46 UTC  CROP  P13 P13_c01.jpg scan_box=602,2232,713,2346 size=682x700
2026-12-01 17:50:46 UTC  CROP  P14 P14_c01.jpg scan_box=877,2256,1014,2341 size=700x434
2026-12-01 17:50:46 UTC  CROP  P16 P16_c01.jpg scan_box=23,315,431,703 size=700x666 on=page.jpg
2026-12-01 17:50:47 UTC  CROP  P17 P17_c01.jpg scan_box=19,810,303,1146 size=592x700 on=page.jpg
2026-12-01 17:51:38 UTC  CROP  P11 P11_c01.jpg scan_box=1417,2122,1579,2190 size=700x294
2026-12-01 17:51:39 UTC  CROP  P12 P12_c01.jpg scan_box=246,2188,589,2261 size=700x149
2026-12-01 17:52:00 UTC  READINGS  places=11 letters=22 seen_sha256=d8d40d390dd40e4476e95a88ec389c2b49c32ed250055c4d6ea0828321da5d2d
2026-12-01 17:53:02 UTC  CROP  P17 P17_c02.jpg scan_box=56,1767,628,1957 size=700x233 on=G03
2026-12-01 17:54:34 UTC  APPLY  places=11 changed=2 page_sha256=f008221a9639886d1798bf6fa15efba87843960320f1cc6b608f489dc639d49b answers_sha256=fd4dda406bc12114cc6c53a96dffa9996272b03ef28458eb3a5b2c2cfbb00b8f unknown_commands=0
2026-12-01 17:54:34 UTC  DONE  all conditions hold
2026-12-01 18:09:59 UTC  DONE  all conditions hold
```
