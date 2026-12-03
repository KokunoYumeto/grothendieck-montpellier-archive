# How the run worked: Q157x1_13_157-1_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_13_157-1_064

Page: cote 157-1, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:46 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=22
2026-12-03 15:37:07 UTC  CROP  P01 P01_c01.jpg scan_box=979,201,1292,305 size=700x233
2026-12-03 15:37:08 UTC  CROP  P04 P04_c01.jpg scan_box=1245,718,1640,866 size=700x262 on=page.jpg
2026-12-03 15:37:09 UTC  CROP  P06 P06_c01.jpg scan_box=622,984,731,1046 size=700x398
2026-12-03 15:37:11 UTC  CROP  P07 P07_c01.jpg scan_box=1419,1161,1550,1243 size=700x438
2026-12-03 15:37:12 UTC  CROP  P10 P10_c01.jpg scan_box=348,1406,819,1524 size=700x175
2026-12-03 15:37:13 UTC  CROP  P13 P13_c01.jpg scan_box=364,1627,930,1755 size=700x158
2026-12-03 15:37:15 UTC  CROP  P15 P15_c01.jpg scan_box=963,1848,1232,1952 size=700x271
2026-12-03 15:37:15 UTC  CROP  P16 P16_c01.jpg scan_box=201,1974,521,2097 size=700x269
2026-12-03 15:37:16 UTC  CROP  P18 P18_c01.jpg scan_box=184,2070,619,2199 size=700x208
2026-12-03 15:37:17 UTC  CROP  P20 P20_c01.jpg scan_box=1309,2093,1444,2170 size=700x399
2026-12-03 15:37:18 UTC  CROP  P21 P21_c01.jpg scan_box=941,2164,1604,2333 size=700x178
2026-12-03 15:37:19 UTC  CROP  P24 P24_c01.jpg scan_box=24,1834,506,2327 size=684x700 on=G05
2026-12-03 15:38:40 UTC  CROP  P24 P24_c02.jpg scan_box=56,1894,297,2323 size=393x700 on=G05
2026-12-03 15:39:08 UTC  READINGS  places=12 letters=12 seen_sha256=7883db2702ea25b8034762ded8224df17ae5a5f21ef0938423c46e53f258fc78
2026-12-03 15:41:40 UTC  CROP  P18 P18_c02.jpg scan_box=1422,2008,1656,2124 size=700x347
2026-12-03 15:41:41 UTC  CROP  X01 X01_c01.jpg scan_box=661,1623,933,1732 size=700x281 on=G04
2026-12-03 15:41:42 UTC  CROP  X02 X02_c01.jpg scan_box=1237,2261,1509,2348 size=700x224 on=G05
2026-12-03 15:44:07 UTC  APPLY  places=12 changed=11 page_sha256=74b6438c3dac914f8fa55c436de5f011578310e9d240814a340f5a548b9d6d6b answers_sha256=4ac1b0e8004393ea746f36690d3380526b41a00cd017c85f6cddd335a754d482 unknown_commands=0
2026-12-03 15:44:07 UTC  DONE  all conditions hold
2026-12-03 16:07:21 UTC  DONE  all conditions hold
```
