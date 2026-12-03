# How the run worked: Q45_02_45_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_02_45_010

Page: cote 45, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 14:25:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:17:40 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-03 14:18:59 UTC  CROP  P01 P01_c01.jpg scan_box=1212,180,1356,249 size=700x335
2026-12-03 14:19:00 UTC  CROP  P02 P02_c01.jpg scan_box=395,193,565,286 size=700x383
2026-12-03 14:19:01 UTC  CROP  P03 P03_c01.jpg scan_box=647,221,727,299 size=700x682
2026-12-03 14:19:02 UTC  CROP  P04 P04_c01.jpg scan_box=1060,227,1271,304 size=700x255
2026-12-03 14:19:03 UTC  CROP  P05 P05_c01.jpg scan_box=560,319,651,395 size=700x585
2026-12-03 14:19:04 UTC  CROP  P05 P05_c02.jpg scan_box=654,315,788,399 size=700x439
2026-12-03 14:19:05 UTC  CROP  P06 P06_c01.jpg scan_box=1240,323,1337,400 size=700x556
2026-12-03 14:19:06 UTC  CROP  P07 P07_c01.jpg scan_box=424,521,1126,578 size=700x57
2026-12-03 14:19:07 UTC  CROP  P09 P09_c01.jpg scan_box=807,654,1522,725 size=700x70
2026-12-03 14:19:08 UTC  CROP  P10 P10_c01.jpg scan_box=726,757,798,817 size=700x583
2026-12-03 14:19:09 UTC  CROP  P12 P12_c01.jpg scan_box=718,938,1127,1009 size=700x122
2026-12-03 14:19:10 UTC  CROP  P20 P20_c01.jpg scan_box=808,1784,900,1875 size=700x692
2026-12-03 14:19:11 UTC  CROP  P21 P21_c01.jpg scan_box=936,1868,1581,1963 size=700x103 on=G05
2026-12-03 14:19:13 UTC  CROP  P23 P23_c01.jpg scan_box=46,578,317,957 size=501x700 on=page.jpg
2026-12-03 14:19:14 UTC  CROP  P23 P23_c02.jpg scan_box=42,851,395,1246 size=626x700 on=page.jpg
2026-12-03 14:20:26 UTC  CROP  P19 P19_c01.jpg scan_box=1165,1661,1386,1742 size=700x257
2026-12-03 14:20:27 UTC  CROP  P23 P23_c03.jpg scan_box=19,457,418,813 size=700x625 on=page.jpg
2026-12-03 14:20:27 UTC  CROP  P23 P23_c04.jpg scan_box=31,761,438,1242 size=592x700 on=page.jpg
2026-12-03 14:21:33 UTC  READINGS  places=16 letters=31 seen_sha256=cba535c736a66ae07d24189f7ab16181b7dd044b65e493675fa7c4186365c2a1
2026-12-03 14:22:56 UTC  CROP  P07 P07_c02.jpg scan_box=870,516,1406,554 size=700x50
2026-12-03 14:24:01 UTC  CROP  X01 X01_c01.jpg scan_box=268,109,542,203 size=700x240 on=G01
2026-12-03 14:25:34 UTC  APPLY  places=16 changed=9 page_sha256=59484545facb9ca538e185b1a3d3cd5ac9fae74da40045f0b985109f08113b13 answers_sha256=9ad7bde39d14b0120429c33be3d8d825bd3143371e5e8918f2e3c2a2ca88a9cf unknown_commands=0
2026-12-03 14:25:34 UTC  DONE  all conditions hold
```
