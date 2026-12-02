# How the run worked: Q69_06_69_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_06_69_070

Page: cote 69, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 08:57:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 10 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:41 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=26
2026-12-02 08:12:12 UTC  CROP  P01 P01_c01.jpg scan_box=326,45,652,129 size=700x180
2026-12-02 08:12:12 UTC  CROP  P02 P02_c01.jpg scan_box=1209,57,1357,122 size=700x307
2026-12-02 08:12:12 UTC  CROP  P03 P03_c01.jpg scan_box=657,122,822,212 size=700x382
2026-12-02 08:12:12 UTC  CROP  P03 P03_c02.jpg scan_box=891,92,1422,217 size=700x165 on=page.jpg
2026-12-02 08:12:13 UTC  CROP  P04 P04_c01.jpg scan_box=1045,308,1438,394 size=700x153
2026-12-02 08:12:13 UTC  CROP  P09 P09_c01.jpg scan_box=261,743,658,832 size=700x157
2026-12-02 08:12:13 UTC  CROP  P10 P10_c01.jpg scan_box=362,895,727,1017 size=700x234
2026-12-02 08:12:13 UTC  CROP  P10 P10_c02.jpg scan_box=977,880,1438,1002 size=700x185
2026-12-02 08:12:13 UTC  CROP  P11 P11_c01.jpg scan_box=1026,1072,1367,1151 size=700x162
2026-12-02 08:12:13 UTC  CROP  P12 P12_c01.jpg scan_box=439,1128,984,1238 size=700x141
2026-12-02 08:12:13 UTC  CROP  P12 P12_c02.jpg scan_box=971,1128,1340,1239 size=700x211
2026-12-02 08:12:14 UTC  CROP  P13 P13_c01.jpg scan_box=248,1242,946,1316 size=700x74
2026-12-02 08:12:14 UTC  CROP  P14 P14_c01.jpg scan_box=950,1228,1184,1302 size=700x221
2026-12-02 08:12:14 UTC  CROP  P15 P15_c01.jpg scan_box=246,1316,552,1412 size=700x220
2026-12-02 08:12:14 UTC  CROP  P16 P16_c01.jpg scan_box=727,1318,979,1412 size=700x261
2026-12-02 08:12:14 UTC  CROP  P17 P17_c01.jpg scan_box=1127,1305,1411,1410 size=700x259
2026-12-02 08:12:14 UTC  CROP  P18 P18_c01.jpg scan_box=765,1420,1062,1494 size=700x174
2026-12-02 08:12:14 UTC  CROP  P21 P21_c01.jpg scan_box=1052,1510,1344,1616 size=700x254
2026-12-02 08:12:15 UTC  CROP  P21 P21_c02.jpg scan_box=261,1619,569,1714 size=700x216
2026-12-02 08:12:15 UTC  CROP  P24 P24_c01.jpg scan_box=820,1875,1210,1971 size=700x172
2026-12-02 08:12:15 UTC  CROP  P25 P25_c01.jpg scan_box=869,1974,950,2038 size=700x553
2026-12-02 08:12:15 UTC  CROP  P27 P27_c01.jpg scan_box=22,2016,356,2193 size=700x371 on=G06
2026-12-02 08:12:15 UTC  CROP  P28 P28_c01.jpg scan_box=7,1953,494,2193 size=700x345 on=page.jpg
2026-12-02 08:14:15 UTC  READINGS  places=21 letters=41 seen_sha256=2cfc4f142608f2e3c529f1134beaac7fa5910add23c46cbf41196e7745a586d1
2026-12-02 08:15:38 UTC  CROP  P10 P10_c03.jpg scan_box=1330,890,1432,990 size=700x686
2026-12-02 08:15:38 UTC  CROP  P12 P12_c03.jpg scan_box=895,1141,976,1198 size=700x493
2026-12-02 08:17:50 UTC  CROP  X01 X01_c01.jpg scan_box=904,1236,967,1300 size=689x700 on=G04
2026-12-02 08:19:41 UTC  APPLY  places=21 changed=9 page_sha256=327c861a59e33d73fa16f94a85340c1c272ba3cbdd8c2510fba7b7705583338e answers_sha256=75e7e8450cafd10a294ccdba5190fdd1d726173aff3d1f556f8fc530dd06dc61 unknown_commands=0
2026-12-02 08:19:41 UTC  DONE  all conditions hold
2026-12-02 08:55:53 UTC  DONE  all conditions hold
2026-12-02 08:57:24 UTC  DONE  all conditions hold
```
