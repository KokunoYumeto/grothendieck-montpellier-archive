# How the run worked: Q156x9_18_156-9_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_18_156-9_087

Page: cote 156-9, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 14:54:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:47:03 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=18
2026-12-03 14:48:02 UTC  CROP  P01 P01_c01.jpg scan_box=1221,124,1298,210 size=627x700
2026-12-03 14:48:02 UTC  CROP  P02 P02_c01.jpg scan_box=1297,127,1434,208 size=700x414
2026-12-03 14:48:02 UTC  CROP  P03 P03_c01.jpg scan_box=675,206,793,300 size=700x558
2026-12-03 14:48:02 UTC  CROP  P04 P04_c01.jpg scan_box=280,310,360,386 size=700x665
2026-12-03 14:48:02 UTC  CROP  P05 P05_c01.jpg scan_box=1202,303,1520,389 size=700x189
2026-12-03 14:48:02 UTC  CROP  P06 P06_c01.jpg scan_box=826,446,1107,535 size=700x222
2026-12-03 14:48:03 UTC  CROP  P07 P07_c01.jpg scan_box=1222,502,1340,586 size=700x498
2026-12-03 14:48:03 UTC  CROP  P08 P08_c01.jpg scan_box=799,630,897,695 size=700x464
2026-12-03 14:48:03 UTC  CROP  P09 P09_c01.jpg scan_box=989,931,1075,999 size=700x553
2026-12-03 14:48:03 UTC  CROP  P09 P09_c02.jpg scan_box=1056,933,1241,1007 size=700x280
2026-12-03 14:48:03 UTC  CROP  P10 P10_c01.jpg scan_box=965,1007,1339,1089 size=700x153
2026-12-03 14:48:03 UTC  CROP  P11 P11_c01.jpg scan_box=265,1102,503,1186 size=700x247
2026-12-03 14:48:04 UTC  CROP  P12 P12_c01.jpg scan_box=764,1450,871,1502 size=700x340
2026-12-03 14:48:04 UTC  CROP  P13 P13_c01.jpg scan_box=1335,1413,1521,1505 size=700x346
2026-12-03 14:48:04 UTC  CROP  P16 P16_c01.jpg scan_box=820,1817,955,1885 size=700x353
2026-12-03 14:48:04 UTC  CROP  P16 P16_c02.jpg scan_box=1279,1803,1480,1903 size=700x348
2026-12-03 14:48:51 UTC  READINGS  places=14 letters=24 seen_sha256=ead4cf23afa60745fa60b2c6f356cb436f7bb512281c4762d5fa1e27d2dfc429
2026-12-03 14:50:38 UTC  CROP  X01 X01_c01.jpg scan_box=767,712,868,780 size=700x471 on=G02
2026-12-03 14:50:39 UTC  CROP  X02 X02_c01.jpg scan_box=1366,702,1503,777 size=700x383 on=G02
2026-12-03 14:50:39 UTC  CROP  X03 X03_c01.jpg scan_box=556,895,657,963 size=700x471 on=G03
2026-12-03 14:54:35 UTC  APPLY  places=14 changed=13 page_sha256=8fa1514428cf114105b568a3261e50fd2fd7a71c9b31a0e8cdf53417ff49ffbc answers_sha256=7101381ec6c4fd6ede142ab3103b6f8319a4ea754ef2b2966048d473f0602ab0 unknown_commands=0
2026-12-03 14:54:36 UTC  DONE  all conditions hold
```
