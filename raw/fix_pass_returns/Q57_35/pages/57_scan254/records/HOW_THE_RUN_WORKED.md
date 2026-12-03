# How the run worked: Q57_35_57_254

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_35_57_254

Page: cote 57, scan 254. Written by tools/done.py from out/progress.log, 2026-12-03 14:17:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:12:27 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=22
2026-12-03 14:13:34 UTC  CROP  P01 P01_c01.jpg scan_box=289,68,509,136 size=700x216
2026-12-03 14:13:34 UTC  CROP  P02 P02_c01.jpg scan_box=874,85,1087,189 size=700x342
2026-12-03 14:13:35 UTC  CROP  P03 P03_c01.jpg scan_box=1184,106,1413,193 size=700x266
2026-12-03 14:13:35 UTC  CROP  P03 P03_c02.jpg scan_box=1454,109,1598,212 size=700x501
2026-12-03 14:13:35 UTC  CROP  P04 P04_c01.jpg scan_box=305,271,487,360 size=700x342
2026-12-03 14:13:35 UTC  CROP  P07 P07_c01.jpg scan_box=467,381,679,459 size=700x258
2026-12-03 14:13:35 UTC  CROP  P09 P09_c01.jpg scan_box=1392,483,1624,588 size=700x317
2026-12-03 14:13:35 UTC  CROP  P10 P10_c01.jpg scan_box=376,984,626,1072 size=700x246
2026-12-03 14:13:36 UTC  CROP  P12 P12_c01.jpg scan_box=1105,1061,1267,1148 size=700x376
2026-12-03 14:13:36 UTC  CROP  P13 P13_c01.jpg scan_box=1454,1065,1593,1144 size=700x398
2026-12-03 14:13:36 UTC  CROP  P14 P14_c01.jpg scan_box=534,1231,954,1385 size=700x257
2026-12-03 14:13:36 UTC  CROP  P14 P14_c02.jpg scan_box=1215,1246,1687,1430 size=700x273
2026-12-03 14:13:36 UTC  CROP  P15 P15_c01.jpg scan_box=868,1687,1188,1781 size=700x206
2026-12-03 14:13:36 UTC  CROP  P17 P17_c01.jpg scan_box=383,1912,592,1980 size=700x228
2026-12-03 14:13:36 UTC  CROP  P18 P18_c01.jpg scan_box=693,1854,1036,1967 size=700x231
2026-12-03 14:13:37 UTC  CROP  P19 P19_c01.jpg scan_box=1025,1895,1245,1992 size=700x309
2026-12-03 14:13:37 UTC  CROP  P20 P20_c01.jpg scan_box=1218,1929,1405,2005 size=700x284
2026-12-03 14:13:37 UTC  CROP  P22 P22_c01.jpg scan_box=1409,2025,1550,2109 size=700x417
2026-12-03 14:13:37 UTC  CROP  P23 P23_c01.jpg scan_box=11,1933,244,2143 size=700x631
2026-12-03 14:14:35 UTC  READINGS  places=18 letters=34 seen_sha256=9acc07b96e852fbb17cb509ee54164a24bb4eae148c1b6c5e1325959018c48f4
2026-12-03 14:15:26 UTC  CROP  P10 P10_c02.jpg scan_box=352,924,1115,1007 size=700x76
2026-12-03 14:15:27 UTC  CROP  P23 P23_c02.jpg scan_box=312,1364,377,1425 size=700x657 on=G02
2026-12-03 14:15:27 UTC  CROP  P14 P14_c03.jpg scan_box=919,1252,1301,1375 size=700x225
2026-12-03 14:15:27 UTC  CROP  P12 P12_c02.jpg scan_box=961,1041,1115,1113 size=700x327
2026-12-03 14:17:27 UTC  APPLY  places=18 changed=7 page_sha256=d8b4d23c597a531c4c574fbcc3c0477f49b0c557414d0d9fd3810b4789a87daf answers_sha256=b71a07397019ad185688904ef69da00dd039f27be346933e509bb866137f075e unknown_commands=0
2026-12-03 14:17:27 UTC  DONE  all conditions hold
```
