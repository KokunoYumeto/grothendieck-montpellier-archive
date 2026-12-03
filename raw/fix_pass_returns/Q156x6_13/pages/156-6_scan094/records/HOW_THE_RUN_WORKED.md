# How the run worked: Q156x6_13_156-6_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_13_156-6_094

Page: cote 156-6, scan 94. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:35 UTC  PLACES  places=12 pictures=4 his=4 placed_by_map=16
2026-12-03 15:19:22 UTC  CROP  P01 P01_c01.jpg scan_box=438,163,783,255 size=700x187
2026-12-03 15:19:22 UTC  CROP  P02 P02_c01.jpg scan_box=815,166,1016,247 size=700x282
2026-12-03 15:19:23 UTC  CROP  P04 P04_c01.jpg scan_box=671,356,810,438 size=700x413
2026-12-03 15:19:23 UTC  CROP  P05 P05_c01.jpg scan_box=1114,489,1513,667 size=700x312
2026-12-03 15:19:23 UTC  CROP  P07 P07_c01.jpg scan_box=749,730,889,798 size=700x340
2026-12-03 15:19:23 UTC  CROP  P08 P08_c01.jpg scan_box=580,756,868,900 size=700x350
2026-12-03 15:19:24 UTC  CROP  P10 P10_c01.jpg scan_box=747,894,799,952 size=628x700
2026-12-03 15:19:24 UTC  CROP  P11 P11_c01.jpg scan_box=1389,1013,1534,1079 size=700x319
2026-12-03 15:19:24 UTC  CROP  P12 P12_c01.jpg scan_box=342,1293,448,1369 size=700x502
2026-12-03 15:19:24 UTC  CROP  P14 P14_c01.jpg scan_box=652,1360,1040,1461 size=700x182
2026-12-03 15:19:25 UTC  CROP  P15 P15_c01.jpg scan_box=313,1489,547,1578 size=700x266
2026-12-03 15:19:25 UTC  CROP  P16 P16_c01.jpg scan_box=764,1584,899,1626 size=700x218
2026-12-03 15:23:08 UTC  READINGS  places=12 letters=23 seen_sha256=c63e34b6d3209516e0850f72827825c5d8e05a09e24a8d9638c7c98716c3d130
2026-12-03 15:26:57 UTC  CROP  X01 X01_c01.jpg scan_box=1442,223,1646,355 size=700x453 on=page.jpg
2026-12-03 15:26:57 UTC  CROP  P10 P10_c02.jpg scan_box=758,910,1006,996 size=700x243
2026-12-03 15:35:27 UTC  APPLY  places=12 changed=7 page_sha256=ce949f7628c0ed1b2548120ee1c8de11a82e08f08aea4c1ad49db2bbdc1b0b33 answers_sha256=4805de3b0bd28251b4b44575824f4344750131e0a4bd2ad64d16361c8599eb82 unknown_commands=0
2026-12-03 15:35:27 UTC  DONE  all conditions hold
2026-12-03 15:35:57 UTC  DONE  all conditions hold
```
