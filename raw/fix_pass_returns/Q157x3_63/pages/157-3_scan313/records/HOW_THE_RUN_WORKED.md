# How the run worked: Q157x3_63_157-3_313

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_63_157-3_313

Page: cote 157-3, scan 313. Written by tools/done.py from out/progress.log, 2026-12-03 18:20:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:15:26 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=23
2026-12-03 18:16:02 UTC  CROP  P02 P02_c01.jpg scan_box=639,257,1044,389 size=700x228
2026-12-03 18:16:02 UTC  CROP  P05 P05_c01.jpg scan_box=259,539,531,611 size=700x185
2026-12-03 18:16:02 UTC  CROP  P06 P06_c01.jpg scan_box=567,566,1101,862 size=700x388
2026-12-03 18:16:02 UTC  CROP  P07 P07_c01.jpg scan_box=843,859,1112,981 size=700x317
2026-12-03 18:16:03 UTC  CROP  P09 P09_c01.jpg scan_box=1117,1022,1220,1080 size=700x394
2026-12-03 18:16:03 UTC  CROP  P13 P13_c01.jpg scan_box=272,1281,395,1360 size=700x450
2026-12-03 18:16:03 UTC  CROP  P14 P14_c01.jpg scan_box=649,1325,1078,1603 size=700x454
2026-12-03 18:16:03 UTC  CROP  P15 P15_c01.jpg scan_box=1032,1633,1244,1705 size=700x238
2026-12-03 18:16:03 UTC  CROP  P16 P16_c01.jpg scan_box=267,1750,647,1928 size=700x328
2026-12-03 18:16:04 UTC  CROP  P17 P17_c01.jpg scan_box=267,1918,523,1983 size=700x178
2026-12-03 18:16:04 UTC  CROP  P19 P19_c01.jpg scan_box=1453,1903,1608,1993 size=700x406
2026-12-03 18:16:04 UTC  CROP  P20 P20_c01.jpg scan_box=823,2045,1122,2155 size=700x258
2026-12-03 18:16:04 UTC  CROP  P22 P22_c01.jpg scan_box=952,2128,1094,2203 size=700x370
2026-12-03 18:16:04 UTC  CROP  P24 P24_c01.jpg scan_box=35,1706,594,2328 size=629x700 on=page.jpg
2026-12-03 18:17:32 UTC  CROP  P24 P24_c02.jpg scan_box=39,1805,423,2316 size=526x700 on=page.jpg
2026-12-03 18:18:05 UTC  READINGS  places=14 letters=14 seen_sha256=f97c2eb8e5913f73c642b97e255901e1c0160d5a2c030d45f3ab05a9c720068a
2026-12-03 18:19:33 UTC  CROP  P24 P24_c03.jpg scan_box=331,1714,582,1961 size=700x689 on=page.jpg
2026-12-03 18:20:51 UTC  APPLY  places=14 changed=9 page_sha256=fef36454557e7fe3c972f61d6c1dbecf2ec8786b753fa8832299800b85ffe890 answers_sha256=4a1d6362147d18c88bde21e61cff56a266ad4c61152d66613eb49be1b344afa6 unknown_commands=0
2026-12-03 18:20:51 UTC  DONE  all conditions hold
```
