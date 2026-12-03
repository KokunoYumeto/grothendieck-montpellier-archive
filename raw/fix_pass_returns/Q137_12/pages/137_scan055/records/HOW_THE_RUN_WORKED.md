# How the run worked: Q137_12_137_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_12_137_055

Page: cote 137, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 14:15:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:07:32 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=28
2026-12-03 14:09:09 UTC  CROP  P01 P01_c01.jpg scan_box=464,44,632,121 size=700x321
2026-12-03 14:09:09 UTC  CROP  P01 P01_c02.jpg scan_box=1032,36,1325,174 size=700x330
2026-12-03 14:09:09 UTC  CROP  P02 P02_c01.jpg scan_box=803,175,1113,265 size=700x203
2026-12-03 14:09:09 UTC  CROP  P02 P02_c02.jpg scan_box=940,360,1240,461 size=700x236
2026-12-03 14:09:10 UTC  CROP  P05 P05_c01.jpg scan_box=915,626,1000,702 size=700x626
2026-12-03 14:09:10 UTC  CROP  P07 P07_c01.jpg scan_box=405,758,492,819 size=700x491
2026-12-03 14:09:10 UTC  CROP  P08 P08_c01.jpg scan_box=992,700,1175,792 size=700x352
2026-12-03 14:09:10 UTC  CROP  P09 P09_c01.jpg scan_box=366,845,521,922 size=700x348
2026-12-03 14:09:10 UTC  CROP  P10 P10_c01.jpg scan_box=921,805,1113,893 size=700x321
2026-12-03 14:09:10 UTC  CROP  P11 P11_c01.jpg scan_box=1168,769,1491,881 size=700x243
2026-12-03 14:09:10 UTC  CROP  P12 P12_c01.jpg scan_box=1107,862,1485,945 size=700x154
2026-12-03 14:09:10 UTC  CROP  P13 P13_c01.jpg scan_box=362,974,802,1059 size=700x135
2026-12-03 14:09:11 UTC  CROP  P15 P15_c01.jpg scan_box=1056,942,1278,1016 size=700x233
2026-12-03 14:09:11 UTC  CROP  P16 P16_c01.jpg scan_box=1082,972,1293,1048 size=700x252
2026-12-03 14:09:11 UTC  CROP  P19 P19_c01.jpg scan_box=491,1271,727,1453 size=700x540
2026-12-03 14:09:11 UTC  CROP  P19 P19_c02.jpg scan_box=927,1248,1168,1340 size=700x267
2026-12-03 14:09:11 UTC  CROP  P20 P20_c01.jpg scan_box=647,1507,782,1583 size=700x394
2026-12-03 14:09:11 UTC  CROP  P22 P22_c01.jpg scan_box=668,1649,811,1751 size=700x499
2026-12-03 14:09:12 UTC  CROP  P24 P24_c01.jpg scan_box=357,1893,455,1985 size=700x657
2026-12-03 14:09:12 UTC  CROP  P27 P27_c01.jpg scan_box=859,1989,1141,2055 size=700x164
2026-12-03 14:09:12 UTC  CROP  P28 P28_c01.jpg scan_box=467,2070,545,2158 size=620x700
2026-12-03 14:10:14 UTC  CROP  P01 P01_c03.jpg scan_box=1339,43,1460,135 size=700x532
2026-12-03 14:10:14 UTC  CROP  P02 P02_c03.jpg scan_box=1293,367,1469,450 size=700x330
2026-12-03 14:10:15 UTC  CROP  P19 P19_c03.jpg scan_box=247,1385,517,1472 size=700x226
2026-12-03 14:11:26 UTC  READINGS  places=20 letters=40 seen_sha256=2666d981f8f1fa6773fd05aa451dd095feeae3b97f6da8e870f3558aa0132870
2026-12-03 14:12:47 UTC  CROP  P19 P19_c04.jpg scan_box=58,1354,360,1480 size=700x292 on=page.jpg
2026-12-03 14:12:47 UTC  CROP  X01 X01_c01.jpg scan_box=570,1900,700,1964 size=700x345 on=G06
2026-12-03 14:15:47 UTC  APPLY  places=20 changed=14 page_sha256=c9d116f810b281fffc5cac13edce7bb7d48f25edc94bff6a8c3b9444ed06be75 answers_sha256=09013d10e712d3a9c794eaa68582e9fb68f1f1547adc2be00adae25e01ae6b70 unknown_commands=0
2026-12-03 14:15:47 UTC  DONE  all conditions hold
```
