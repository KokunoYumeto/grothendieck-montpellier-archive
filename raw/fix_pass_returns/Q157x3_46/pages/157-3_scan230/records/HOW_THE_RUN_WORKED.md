# How the run worked: Q157x3_46_157-3_230

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_46_157-3_230

Page: cote 157-3, scan 230. Written by tools/done.py from out/progress.log, 2026-12-03 19:11:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:59:20 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=13
2026-12-03 19:00:21 UTC  CROP  P02 P02_c01.jpg scan_box=809,146,890,205 size=700x510
2026-12-03 19:00:21 UTC  CROP  P03 P03_c01.jpg scan_box=538,185,670,248 size=700x334
2026-12-03 19:00:21 UTC  CROP  P04 P04_c01.jpg scan_box=840,345,938,406 size=700x436
2026-12-03 19:00:21 UTC  CROP  P04 P04_c02.jpg scan_box=1102,330,1229,427 size=700x535
2026-12-03 19:00:21 UTC  CROP  P08 P08_c01.jpg scan_box=704,1169,868,1283 size=700x487
2026-12-03 19:00:21 UTC  CROP  P09 P09_c01.jpg scan_box=281,1410,394,1495 size=700x527
2026-12-03 19:00:21 UTC  CROP  P10 P10_c01.jpg scan_box=609,1446,937,1565 size=700x254
2026-12-03 19:00:22 UTC  CROP  P10 P10_c02.jpg scan_box=1187,1408,1394,1505 size=700x328
2026-12-03 19:00:22 UTC  CROP  P11 P11_c01.jpg scan_box=642,1684,1135,1804 size=700x170
2026-12-03 19:00:22 UTC  CROP  P11 P11_c02.jpg scan_box=283,1798,754,1912 size=700x169
2026-12-03 19:00:22 UTC  CROP  P11 P11_c03.jpg scan_box=568,1897,1174,2028 size=700x151
2026-12-03 19:00:22 UTC  CROP  P12 P12_c01.jpg scan_box=1037,1895,1542,2022 size=700x176
2026-12-03 19:00:22 UTC  CROP  P13 P13_c01.jpg scan_box=646,2105,972,2212 size=700x230
2026-12-03 19:01:49 UTC  READINGS  places=9 letters=9 seen_sha256=7995d1b4ab5ce035bd021b9e66f28e77c114bd0e8396f29345902643d0800bb7
2026-12-03 19:03:44 UTC  APPLY  places=9 changed=8 page_sha256=d22de206ff31856fa63be521832a6b8ad4d853e48775656e69f5455d9df0f77e answers_sha256=df9690cfbdae0f095dd3f85715915ba3a668f5b05f73dc446345333f0ffd8844 unknown_commands=0
2026-12-03 19:03:44 UTC  DONE  all conditions hold
2026-12-03 19:11:44 UTC  DONE  all conditions hold
```
