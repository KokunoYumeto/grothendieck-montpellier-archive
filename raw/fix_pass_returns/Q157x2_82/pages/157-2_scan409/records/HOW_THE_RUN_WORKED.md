# How the run worked: Q157x2_82_157-2_409

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_82_157-2_409

Page: cote 157-2, scan 409. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:17 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=16
2026-12-03 15:59:25 UTC  CROP  P01 P01_c01.jpg scan_box=629,23,987,92 size=700x135
2026-12-03 15:59:25 UTC  CROP  P02 P02_c01.jpg scan_box=1100,126,1373,214 size=700x226
2026-12-03 15:59:25 UTC  CROP  P03 P03_c01.jpg scan_box=506,279,957,391 size=700x174
2026-12-03 15:59:26 UTC  CROP  P04 P04_c01.jpg scan_box=399,414,491,485 size=700x540
2026-12-03 15:59:26 UTC  CROP  P07 P07_c01.jpg scan_box=1289,820,1632,964 size=700x294
2026-12-03 15:59:26 UTC  CROP  P09 P09_c01.jpg scan_box=545,1385,987,1505 size=700x190
2026-12-03 15:59:26 UTC  CROP  P09 P09_c02.jpg scan_box=616,1519,948,1691 size=700x363
2026-12-03 15:59:27 UTC  CROP  P10 P10_c01.jpg scan_box=1106,1660,1330,1734 size=700x231
2026-12-03 15:59:27 UTC  CROP  P12 P12_c01.jpg scan_box=651,1784,767,1850 size=700x398 on=G06
2026-12-03 15:59:27 UTC  CROP  P13 P13_c01.jpg scan_box=632,1851,773,1956 size=700x521
2026-12-03 15:59:27 UTC  CROP  P14 P14_c01.jpg scan_box=277,2120,425,2222 size=700x482
2026-12-03 15:59:28 UTC  CROP  P15 P15_c01.jpg scan_box=1456,2096,1580,2156 size=700x339 on=G07
2026-12-03 16:00:24 UTC  READINGS  places=11 letters=11 seen_sha256=a299274dd43a8e5a98c6fe66699629dbeb598e49992d99d10c6cb2a0ca00edfa
2026-12-03 16:00:54 UTC  CROP  P09 P09_c03.jpg scan_box=1042,1363,1283,1461 size=700x285
2026-12-03 16:02:42 UTC  APPLY  places=11 changed=7 page_sha256=c3d75b7091b995559ef4655de79bbc81d94c5bb5b4e6c3fb953002df41254e71 answers_sha256=2065b03b69f78fa6b1a897f50bdec96e71e794d0ea9ba7794ec355f9b8fa22dd unknown_commands=1
2026-12-03 16:02:42 UTC  DONE  all conditions hold
2026-12-03 16:03:36 UTC  DONE  all conditions hold
```
