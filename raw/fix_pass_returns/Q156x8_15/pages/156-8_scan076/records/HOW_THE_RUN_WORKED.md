# How the run worked: Q156x8_15_156-8_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_15_156-8_076

Page: cote 156-8, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:29 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=20
2026-12-03 15:19:32 UTC  CROP  P01 P01_c01.jpg scan_box=1046,68,1174,151 size=700x454
2026-12-03 15:19:32 UTC  CROP  P01 P01_c02.jpg scan_box=1322,69,1468,143 size=700x355
2026-12-03 15:19:33 UTC  CROP  P02 P02_c01.jpg scan_box=1268,226,1601,320 size=700x198
2026-12-03 15:19:33 UTC  CROP  P04 P04_c01.jpg scan_box=1354,511,1609,582 size=700x195
2026-12-03 15:19:34 UTC  CROP  P05 P05_c01.jpg scan_box=296,644,494,738 size=700x332
2026-12-03 15:19:34 UTC  CROP  P07 P07_c01.jpg scan_box=805,729,926,799 size=700x405
2026-12-03 15:19:35 UTC  CROP  P09 P09_c01.jpg scan_box=1381,996,1614,1055 size=700x177
2026-12-03 15:19:35 UTC  CROP  P11 P11_c01.jpg scan_box=527,1214,1012,1306 size=700x133
2026-12-03 15:19:36 UTC  CROP  P11 P11_c02.jpg scan_box=1147,1175,1517,1268 size=700x176
2026-12-03 15:19:36 UTC  CROP  P12 P12_c01.jpg scan_box=851,1424,988,1491 size=700x342
2026-12-03 15:19:37 UTC  CROP  P13 P13_c01.jpg scan_box=1369,1425,1521,1480 size=700x253
2026-12-03 15:19:38 UTC  CROP  P14 P14_c01.jpg scan_box=837,1635,1024,1716 size=700x303
2026-12-03 15:19:38 UTC  CROP  P16 P16_c01.jpg scan_box=1481,1825,1580,1910 size=700x601
2026-12-03 15:19:39 UTC  CROP  P18 P18_c01.jpg scan_box=335,2107,469,2193 size=700x449
2026-12-03 15:19:40 UTC  CROP  P19 P19_c01.jpg scan_box=749,2074,963,2182 size=700x353
2026-12-03 15:19:40 UTC  CROP  P20 P20_c01.jpg scan_box=1359,2051,1576,2138 size=700x281
2026-12-03 15:20:51 UTC  READINGS  places=14 letters=24 seen_sha256=af258ee76876c14b849c7ea553f1b5199000055e0049f4e69868de8eb706109e
2026-12-03 15:22:12 UTC  APPLY  places=14 changed=6 page_sha256=adf0f5864a87457f70b59ca943a8b8777f8c600c69139111505e64be0005c99e answers_sha256=f20a4bf01d7e55d8b2dc0b842c37859ac3f98833b55fea800e226f4fa714e04f unknown_commands=0
2026-12-03 15:22:12 UTC  DONE  all conditions hold
```
