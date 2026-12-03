# How the run worked: Q25_24_25_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_24_25_114

Page: cote 25, scan 114. Written by tools/done.py from out/progress.log, 2026-12-03 20:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:16:42 UTC  PLACES  places=8 pictures=7 his=0 placed_by_map=31
2026-12-03 20:16:52 UTC  CROP  P01 P01_c01.jpg scan_box=196,106,484,181 size=700x182
2026-12-03 20:16:52 UTC  CROP  P08 P08_c01.jpg scan_box=533,542,662,609 size=700x364
2026-12-03 20:16:53 UTC  CROP  P10 P10_c01.jpg scan_box=1236,614,1652,689 size=700x126
2026-12-03 20:16:53 UTC  CROP  P11 P11_c01.jpg scan_box=239,671,439,764 size=700x326
2026-12-03 20:16:53 UTC  CROP  P13 P13_c01.jpg scan_box=1292,676,1464,766 size=700x366
2026-12-03 20:16:53 UTC  CROP  P15 P15_c01.jpg scan_box=1447,705,1684,793 size=700x260 on=page.jpg
2026-12-03 20:16:53 UTC  CROP  P22 P22_c01.jpg scan_box=193,966,473,1041 size=700x188
2026-12-03 20:16:53 UTC  CROP  P31 P31_c01.jpg scan_box=277,1816,702,1915 size=700x163
2026-12-03 20:16:53 UTC  CROP  P31 P31_c02.jpg scan_box=650,1810,877,1907 size=700x299
2026-12-03 20:16:53 UTC  CROP  P21 P21_c01.jpg scan_box=694,899,912,994 size=700x305
2026-12-03 20:17:12 UTC  READINGS  places=8 letters=8 seen_sha256=adb28a1d7419d37c10fe2dfd18534af1ea12e4ded5ee625aefd8ab5d8c47084b
2026-12-03 20:17:20 UTC  CROP  P12 P12_c01.jpg scan_box=884,673,1291,769 size=700x165
2026-12-03 20:17:21 UTC  CROP  P24 P24_c01.jpg scan_box=1058,1397,1300,1461 size=700x185
2026-12-03 20:17:21 UTC  CROP  P16 P16_c01.jpg scan_box=753,753,950,842 size=700x316
2026-12-03 20:17:21 UTC  CROP  P03 P03_c01.jpg scan_box=504,372,684,476 size=700x404
2026-12-03 20:17:35 UTC  CROP  X01 X01_c01.jpg scan_box=1063,1392,1296,1459 size=700x201 on=G06
2026-12-03 20:17:35 UTC  CROP  X02 X02_c01.jpg scan_box=700,899,907,992 size=700x314 on=G04
2026-12-03 20:17:35 UTC  CROP  X03 X03_c01.jpg scan_box=768,758,950,834 size=700x292 on=G03
2026-12-03 20:18:04 UTC  APPLY  places=8 changed=10 page_sha256=77fbaf2c329fe901008beb33bc8d5232d53aa4e161f0bcc746732db02c43ae20 answers_sha256=1c385adcdeeb18b9a2e0c283f9c8ee548fcba59fabae10e3dcad5b3fc8dc4e55 unknown_commands=0
2026-12-03 20:18:04 UTC  DONE  all conditions hold
2026-12-03 20:19:20 UTC  DONE  all conditions hold
```
