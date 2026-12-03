# How the run worked: Q156x8_22_156-8_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_22_156-8_113

Page: cote 156-8, scan 113. Written by tools/done.py from out/progress.log, 2026-12-03 13:22:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:59:12 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=20
2026-12-03 13:00:03 UTC  CROP  P01 P01_c01.jpg scan_box=575,87,701,239 size=580x700
2026-12-03 13:00:03 UTC  CROP  P01 P01_c02.jpg scan_box=820,63,952,163 size=700x530
2026-12-03 13:00:03 UTC  CROP  P02 P02_c01.jpg scan_box=747,363,874,456 size=700x513
2026-12-03 13:00:03 UTC  CROP  P03 P03_c01.jpg scan_box=583,540,692,623 size=700x533
2026-12-03 13:00:03 UTC  CROP  P05 P05_c01.jpg scan_box=913,738,1060,827 size=700x424
2026-12-03 13:00:03 UTC  CROP  P08 P08_c01.jpg scan_box=1223,1158,1474,1269 size=700x310
2026-12-03 13:00:04 UTC  CROP  P09 P09_c01.jpg scan_box=628,1302,824,1367 size=700x232
2026-12-03 13:00:04 UTC  CROP  P14 P14_c01.jpg scan_box=1423,1732,1534,1828 size=700x605
2026-12-03 13:00:04 UTC  CROP  P16 P16_c01.jpg scan_box=381,2067,471,2148 size=700x630
2026-12-03 13:00:04 UTC  CROP  P18 P18_c01.jpg scan_box=586,2254,793,2324 size=700x237
2026-12-03 13:00:04 UTC  CROP  P19 P19_c01.jpg scan_box=1315,2249,1458,2292 size=700x210
2026-12-03 13:00:04 UTC  CROP  P20 P20_c01.jpg scan_box=814,2300,1018,2347 size=700x161
2026-12-03 13:00:04 UTC  CROP  P20 P20_c02.jpg scan_box=1188,2293,1380,2346 size=700x193
2026-12-03 13:00:05 UTC  CROP  P21 P21_c01.jpg scan_box=22,949,356,1187 size=700x499
2026-12-03 13:01:09 UTC  CROP  P01 P01_c03.jpg scan_box=539,159,727,259 size=700x372 on=page.jpg
2026-12-03 13:01:09 UTC  CROP  P14 P14_c02.jpg scan_box=838,1860,930,1924 size=700x487
2026-12-03 13:01:28 UTC  READINGS  places=14 letters=25 seen_sha256=493d989cd311565bbab46cd0fb1afccd2d719dea5e8ca30ffbbec91acdd885dd
2026-12-03 13:02:26 UTC  CROP  X01 X01_c01.jpg scan_box=840,826,943,919 size=700x632 on=G03
2026-12-03 13:03:20 UTC  APPLY  places=14 changed=6 page_sha256=3d2a22168ddfc427ac4b28fc01b0c98788439fa6f077402023007f69f4ee9c2d answers_sha256=cd95a6f07b6bef214d70e9d1780f9a9eca6db0a131993556be9b2f6830ed4508 unknown_commands=0
2026-12-03 13:03:20 UTC  DONE  all conditions hold
2026-12-03 13:22:03 UTC  DONE  all conditions hold
```
