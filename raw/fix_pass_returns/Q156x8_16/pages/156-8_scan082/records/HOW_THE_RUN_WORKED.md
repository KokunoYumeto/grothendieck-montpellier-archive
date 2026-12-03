# How the run worked: Q156x8_16_156-8_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_16_156-8_082

Page: cote 156-8, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:57 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=15
2026-12-03 15:28:51 UTC  CROP  P01 P01_c01.jpg scan_box=276,169,712,261 size=700x148
2026-12-03 15:28:52 UTC  CROP  P02 P02_c01.jpg scan_box=468,217,736,330 size=700x295
2026-12-03 15:28:53 UTC  CROP  P03 P03_c01.jpg scan_box=862,398,1045,468 size=700x268
2026-12-03 15:28:54 UTC  CROP  P04 P04_c01.jpg scan_box=276,550,829,659 size=700x138
2026-12-03 15:28:55 UTC  CROP  P08 P08_c01.jpg scan_box=1010,1133,1150,1199 size=700x330
2026-12-03 15:28:56 UTC  CROP  P10 P10_c01.jpg scan_box=267,1375,342,1469 size=559x700
2026-12-03 15:28:57 UTC  CROP  P14 P14_c01.jpg scan_box=774,1784,871,1836 size=700x375
2026-12-03 15:28:58 UTC  CROP  P15 P15_c01.jpg scan_box=508,1852,737,1932 size=700x245
2026-12-03 15:28:58 UTC  CROP  P15 P15_c02.jpg scan_box=642,1909,815,2013 size=700x421
2026-12-03 15:28:59 UTC  CROP  P15 P15_c03.jpg scan_box=1335,1971,1536,2071 size=700x348
2026-12-03 15:30:14 UTC  CROP  X01 X01_c01.jpg scan_box=969,1426,1071,1509 size=700x570 on=G04
2026-12-03 15:30:14 UTC  READINGS  places=8 letters=14 seen_sha256=8086fd5243f0c616b709176a7f822b4ba1d2b33d46caf6cef3e793284bfeef09
2026-12-03 15:32:32 UTC  APPLY  places=8 changed=6 page_sha256=986595de3316c160a2a972f97027a58fadec059f8ca31bd055c02b8d75ed4b85 answers_sha256=e2e3ad94e4a34fe4810a5c9b171c2e8e27a404d1a3be06928492e290a55975dc unknown_commands=0
2026-12-03 15:32:33 UTC  DONE  all conditions hold
```
