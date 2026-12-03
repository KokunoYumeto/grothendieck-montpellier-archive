# How the run worked: Q157x2_75_157-2_374

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_75_157-2_374

Page: cote 157-2, scan 374. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:55 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=12
2026-12-03 15:46:16 UTC  CROP  P01 P01_c01.jpg scan_box=560,188,711,293 size=700x487
2026-12-03 15:46:17 UTC  CROP  P03 P03_c01.jpg scan_box=1105,411,1381,468 size=700x145
2026-12-03 15:46:19 UTC  CROP  P04 P04_c01.jpg scan_box=397,729,672,836 size=700x272
2026-12-03 15:46:19 UTC  CROP  P05 P05_c01.jpg scan_box=456,904,790,1050 size=700x306
2026-12-03 15:46:20 UTC  CROP  P06 P06_c01.jpg scan_box=223,1057,652,1197 size=700x228
2026-12-03 15:46:20 UTC  CROP  P07 P07_c01.jpg scan_box=1129,992,1367,1088 size=700x282
2026-12-03 15:46:20 UTC  CROP  P08 P08_c01.jpg scan_box=223,1171,477,1279 size=700x298
2026-12-03 15:46:21 UTC  CROP  P09 P09_c01.jpg scan_box=223,1310,534,1397 size=700x196
2026-12-03 15:46:21 UTC  CROP  P12 P12_c01.jpg scan_box=312,1924,537,2037 size=700x352
2026-12-03 15:46:22 UTC  CROP  P13 P13_c01.jpg scan_box=15,127,251,475 size=475x700 on=page.jpg
2026-12-03 15:46:22 UTC  CROP  P14 P14_c01.jpg scan_box=342,1027,519,1141 size=700x451
2026-12-03 15:46:23 UTC  CROP  P14 P14_c02.jpg scan_box=190,900,442,1055 size=700x431
2026-12-03 15:47:54 UTC  CROP  P14 P14_c03.jpg scan_box=318,698,695,900 size=700x375 on=G03
2026-12-03 15:49:00 UTC  READINGS  places=11 letters=11 seen_sha256=049c60282af66a94839b40dc07cdc545bf84ca8063706c4ad1ceb8a75b1e2b4b
2026-12-03 15:54:38 UTC  APPLY  places=11 changed=10 page_sha256=68aac934196b1d8a45bb018062e7538f546ca0fdfe973db5906d6d848292ec2c answers_sha256=aa7f7993f7cee5107b37d6eade37d2bf6b6c7826b0c4b877cc861934a51295d8 unknown_commands=0
2026-12-03 15:54:38 UTC  DONE  all conditions hold
```
