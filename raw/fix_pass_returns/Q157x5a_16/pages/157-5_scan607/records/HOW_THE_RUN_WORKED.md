# How the run worked: Q157x5a_16_157-5_607

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_16_157-5_607

Page: cote 157-5, scan 607. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:33 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=20
2026-12-03 15:22:15 UTC  CROP  P01 P01_c01.jpg scan_box=317,91,431,150 size=700x362
2026-12-03 15:22:16 UTC  CROP  P04 P04_c01.jpg scan_box=1496,397,1612,486 size=700x537
2026-12-03 15:22:16 UTC  CROP  P09 P09_c01.jpg scan_box=564,1161,712,1253 size=700x435
2026-12-03 15:22:16 UTC  CROP  P10 P10_c01.jpg scan_box=1271,1094,1518,1177 size=700x235
2026-12-03 15:22:17 UTC  CROP  P12 P12_c01.jpg scan_box=1348,1488,1465,1582 size=700x562
2026-12-03 15:22:17 UTC  CROP  P13 P13_c01.jpg scan_box=1276,1607,1492,1692 size=700x275
2026-12-03 15:22:17 UTC  CROP  P15 P15_c01.jpg scan_box=911,1748,1030,1836 size=700x518
2026-12-03 15:22:18 UTC  CROP  P16 P16_c01.jpg scan_box=288,1896,434,2026 size=700x623
2026-12-03 15:22:18 UTC  CROP  P17 P17_c01.jpg scan_box=1119,1836,1301,1940 size=700x400
2026-12-03 15:22:18 UTC  CROP  P18 P18_c01.jpg scan_box=1396,1926,1635,2026 size=700x293
2026-12-03 15:23:19 UTC  READINGS  places=10 letters=10 seen_sha256=75fbf80964730c1721e826cf6943fa1068015e9a9a412207f8fa6a13381ada78
2026-12-03 15:25:48 UTC  APPLY  places=10 changed=6 page_sha256=c5b15508e8bbe577fb61cba6416a3bba44e64f6fcd527cf6edc7957a8ac6c23e answers_sha256=ab1d6202e927d32748563a3a48db2e9a30935ef96b157219598896ebe5df100e unknown_commands=0
2026-12-03 15:25:48 UTC  DONE  all conditions hold
```
