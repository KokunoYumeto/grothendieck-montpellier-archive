# How the run worked: Q157x5a_07_157-5_560

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_07_157-5_560

Page: cote 157-5, scan 560. Written by tools/done.py from out/progress.log, 2026-12-03 17:05:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:58:10 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=22
2026-12-03 16:59:40 UTC  CROP  P04 P04_c01.jpg scan_box=1042,686,1215,762 size=700x308
2026-12-03 16:59:41 UTC  CROP  P10 P10_c01.jpg scan_box=1203,1259,1621,1378 size=700x199
2026-12-03 16:59:41 UTC  CROP  P11 P11_c01.jpg scan_box=265,1496,553,1619 size=700x299
2026-12-03 16:59:41 UTC  CROP  P13 P13_c01.jpg scan_box=278,1753,382,1822 size=700x464
2026-12-03 16:59:42 UTC  CROP  P14 P14_c01.jpg scan_box=456,1709,576,1818 size=700x636
2026-12-03 16:59:42 UTC  CROP  P16 P16_c01.jpg scan_box=36,1809,676,1922 size=700x124 on=page.jpg
2026-12-03 16:59:42 UTC  CROP  P17 P17_c01.jpg scan_box=577,1908,932,1990 size=700x162
2026-12-03 16:59:42 UTC  CROP  P23 P23_c01.jpg scan_box=19,1750,328,2044 size=700x666
2026-12-03 16:59:43 UTC  CROP  P24 P24_c01.jpg scan_box=288,1973,632,2258 size=700x580
2026-12-03 16:59:43 UTC  CROP  X01 X01_c01.jpg scan_box=785,1408,934,1470 size=700x291 on=G03
2026-12-03 17:00:45 UTC  CROP  P16 P16_c02.jpg scan_box=219,1868,502,2005 size=700x339 on=M01
2026-12-03 17:01:24 UTC  READINGS  places=9 letters=9 seen_sha256=bb06e3d8c4ed64e1469208a5d81b85db06fb65f713333c960789a6b50df05d60
2026-12-03 17:03:01 UTC  CROP  X02 X02_c01.jpg scan_box=526,2189,1244,2326 size=700x134 on=G04
2026-12-03 17:05:17 UTC  APPLY  places=9 changed=10 page_sha256=d1196eb54ce7126220155d416a1f82fa99d724d400ddb49cb5e1b21235bf754a answers_sha256=db93de07178b205670ce44bba6472cf0a58ebbb44a728f5a2812538efee4b8e7 unknown_commands=0
2026-12-03 17:05:17 UTC  DONE  all conditions hold
```
