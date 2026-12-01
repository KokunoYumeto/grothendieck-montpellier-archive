# How the run worked: N34_08_34_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_08_34_091

Page: cote 34, scan 91. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:46:32 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=9
2026-12-01 17:47:19 UTC  CROP  P02 P02_c01.jpg scan_box=1471,110,1681,213 size=700x343 on=page.jpg
2026-12-01 17:47:20 UTC  CROP  P03 P03_c01.jpg scan_box=317,325,427,429 size=700x662
2026-12-01 17:47:20 UTC  CROP  P03 P03_c02.jpg scan_box=423,328,621,428 size=700x354
2026-12-01 17:47:20 UTC  CROP  P10 P10_c01.jpg scan_box=876,796,1353,875 size=700x116
2026-12-01 17:47:20 UTC  CROP  P11 P11_c01.jpg scan_box=339,921,685,1030 size=700x221
2026-12-01 17:47:21 UTC  CROP  P12 P12_c01.jpg scan_box=700,869,944,980 size=700x318
2026-12-01 17:47:21 UTC  CROP  P13 P13_c01.jpg scan_box=496,1038,752,1137 size=700x271
2026-12-01 17:47:21 UTC  CROP  P13 P13_c02.jpg scan_box=758,1016,1167,1109 size=700x159
2026-12-01 17:47:21 UTC  CROP  P13 P13_c03.jpg scan_box=1165,1006,1498,1092 size=700x181
2026-12-01 17:47:22 UTC  CROP  P16 P16_c01.jpg scan_box=653,1340,930,1431 size=700x230
2026-12-01 17:47:22 UTC  CROP  P16 P16_c02.jpg scan_box=949,1298,1261,1412 size=700x256
2026-12-01 17:47:22 UTC  CROP  P17 P17_c01.jpg scan_box=1112,1441,1237,1509 size=700x381
2026-12-01 17:47:22 UTC  CROP  P23 P23_c01.jpg scan_box=667,1912,1066,2019 size=700x188
2026-12-01 17:47:22 UTC  CROP  P23 P23_c02.jpg scan_box=1406,1920,1605,1993 size=700x257
2026-12-01 17:47:49 UTC  CROP  P13 P13_c04.jpg scan_box=705,1055,750,1120 size=485x700
2026-12-01 17:48:14 UTC  READINGS  places=9 letters=18 seen_sha256=2eb229f2e1f0f129ffdc4d004328e760ca2d5ee1ad5c59969c539fff44323b58
2026-12-01 17:49:18 UTC  APPLY  places=9 changed=6 page_sha256=db14f62f247d8f1d61d3eda20d7c3ab2c6a34c5424ee461464038c96abd40111 answers_sha256=dc3b71414b8aacef47f5df347bb9157ecdea2d54f52b40714e0b4e02f44ec849 unknown_commands=0
2026-12-01 17:49:19 UTC  DONE  all conditions hold
2026-12-01 18:06:58 UTC  DONE  all conditions hold
```
