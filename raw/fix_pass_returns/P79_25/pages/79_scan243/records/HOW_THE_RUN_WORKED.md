# How the run worked: P79_25_79_243

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_25_79_243

Page: cote 79, scan 243. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:35:09 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=17
2026-12-01 18:41:17 UTC  CROP  P01 P01_c01.jpg scan_box=1410,229,1638,350 size=700x371
2026-12-01 18:41:17 UTC  CROP  P02 P02_c01.jpg scan_box=276,433,430,504 size=700x323
2026-12-01 18:41:18 UTC  CROP  P03 P03_c01.jpg scan_box=674,479,910,574 size=700x282
2026-12-01 18:41:18 UTC  CROP  P03 P03_c02.jpg scan_box=1039,488,1189,565 size=700x359
2026-12-01 18:41:19 UTC  CROP  P04 P04_c01.jpg scan_box=769,685,882,745 size=700x372
2026-12-01 18:41:19 UTC  CROP  P05 P05_c01.jpg scan_box=283,770,358,839 size=700x644
2026-12-01 18:41:20 UTC  CROP  P06 P06_c01.jpg scan_box=661,739,830,805 size=700x273
2026-12-01 18:41:21 UTC  CROP  P07 P07_c01.jpg scan_box=835,724,1048,805 size=700x266
2026-12-01 18:41:22 UTC  CROP  P08 P08_c01.jpg scan_box=801,885,1057,976 size=700x249
2026-12-01 18:41:23 UTC  CROP  P08 P08_c02.jpg scan_box=1333,865,1482,961 size=700x451
2026-12-01 18:41:23 UTC  CROP  P09 P09_c01.jpg scan_box=766,1255,942,1337 size=700x326
2026-12-01 18:41:23 UTC  CROP  P09 P09_c02.jpg scan_box=1015,1238,1232,1332 size=700x303
2026-12-01 18:41:24 UTC  CROP  P10 P10_c01.jpg scan_box=795,1361,900,1436 size=700x500
2026-12-01 18:41:24 UTC  CROP  P11 P11_c01.jpg scan_box=619,1452,1023,1555 size=700x178
2026-12-01 18:41:25 UTC  CROP  P11 P11_c02.jpg scan_box=1183,1425,1285,1518 size=700x638
2026-12-01 18:41:25 UTC  CROP  P17 P17_c01.jpg scan_box=999,2226,1224,2300 size=700x230
2026-12-01 18:42:03 UTC  READINGS  places=12 letters=24 seen_sha256=38a2de5a7922ee7ee07e840e84c2e53b933410f9b5de86880a999cc0675d49bb
2026-12-01 18:44:21 UTC  APPLY  places=12 changed=4 page_sha256=c45861c410647d528c0b9adf2250525637a689b48d7ac371a0c797f36a95a7b6 answers_sha256=dff15b5ecada4838408c1a4a303391264ad70a6040fe24aabc6040c8b63b4c8f unknown_commands=0
2026-12-01 18:44:21 UTC  DONE  all conditions hold
```
