# How the run worked: Q29_15_29_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_15_29_090

Page: cote 29, scan 90. Written by tools/done.py from out/progress.log, 2026-12-03 15:00:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P18 (none (G04 x0.83)).

## The log

```
2026-12-03 14:54:09 UTC  PLACES  places=19 pictures=5 his=10 placed_by_map=24
2026-12-03 14:55:12 UTC  CROP  P03 P03_c01.jpg scan_box=939,138,1484,217 size=700x101
2026-12-03 14:55:12 UTC  CROP  P04 P04_c01.jpg scan_box=1077,202,1277,286 size=700x294
2026-12-03 14:55:12 UTC  CROP  P04 P04_c02.jpg scan_box=1297,193,1697,302 size=700x191
2026-12-03 14:55:13 UTC  CROP  P05 P05_c01.jpg scan_box=516,296,849,375 size=700x166
2026-12-03 14:55:13 UTC  CROP  P06 P06_c01.jpg scan_box=855,530,1168,604 size=700x165
2026-12-03 14:55:13 UTC  CROP  P07 P07_c01.jpg scan_box=708,724,915,819 size=700x321
2026-12-03 14:55:13 UTC  CROP  P08 P08_c01.jpg scan_box=1011,727,1262,826 size=700x276
2026-12-03 14:55:13 UTC  CROP  P08 P08_c02.jpg scan_box=1285,696,1605,798 size=700x223
2026-12-03 14:55:14 UTC  CROP  P09 P09_c01.jpg scan_box=530,889,727,962 size=700x259
2026-12-03 14:55:14 UTC  CROP  P10 P10_c01.jpg scan_box=1398,879,1698,990 size=700x259
2026-12-03 14:55:14 UTC  CROP  P11 P11_c01.jpg scan_box=665,1007,970,1098 size=700x209
2026-12-03 14:55:14 UTC  CROP  P11 P11_c02.jpg scan_box=980,992,1506,1093 size=700x134
2026-12-03 14:55:46 UTC  CROP  P11 P11_c03.jpg scan_box=1312,1225,1662,1339 size=700x228
2026-12-03 14:55:46 UTC  CROP  P12 P12_c01.jpg scan_box=965,1337,1268,1405 size=700x157
2026-12-03 14:55:46 UTC  CROP  P13 P13_c01.jpg scan_box=290,1448,407,1515 size=700x401
2026-12-03 14:55:46 UTC  CROP  P15 P15_c01.jpg scan_box=1174,1398,1453,1486 size=700x221
2026-12-03 14:55:47 UTC  CROP  P16 P16_c01.jpg scan_box=654,1512,832,1587 size=700x295
2026-12-03 14:55:47 UTC  CROP  P20 P20_c01.jpg scan_box=1054,1613,1288,1689 size=700x227
2026-12-03 14:55:47 UTC  CROP  P21 P21_c01.jpg scan_box=300,1833,799,1936 size=700x144
2026-12-03 14:55:47 UTC  CROP  P22 P22_c01.jpg scan_box=314,1972,401,2038 size=700x531 on=G05
2026-12-03 14:55:48 UTC  CROP  P23 P23_c01.jpg scan_box=493,1940,910,2038 size=700x165
2026-12-03 14:55:48 UTC  CROP  P23 P23_c02.jpg scan_box=1099,1935,1469,2029 size=700x178
2026-12-03 14:55:48 UTC  CROP  P24 P24_c01.jpg scan_box=809,2038,1135,2122 size=700x180
2026-12-03 14:55:49 UTC  CROP  P26 P26_c01.jpg scan_box=3,1265,438,1669 size=700x650
2026-12-03 14:55:49 UTC  CROP  P26 P26_c02.jpg scan_box=201,974,636,1382 size=700x657
2026-12-03 14:56:33 UTC  READINGS  places=19 letters=36 seen_sha256=9317d5e18778e1532b0fdd2304a4871b1e73061b408ee6fc52a80be917dc198b
2026-12-03 14:57:31 UTC  CROP  X01 X01_c01.jpg scan_box=904,101,1003,179 size=700x552 on=G01
2026-12-03 14:57:31 UTC  CROP  X02 X02_c01.jpg scan_box=1301,108,1694,191 size=700x148 on=G01
2026-12-03 14:57:31 UTC  CROP  X03 X03_c01.jpg scan_box=902,715,1065,804 size=700x382 on=G02
2026-12-03 15:00:20 UTC  APPLY  places=19 changed=18 page_sha256=221d5367775861b51133d1863b708682c7f14b3ee38fa952b38a4d27289f9239 answers_sha256=2c3bb60f03a15ef2e9d55593a0a72e538e98aa3de340571bcc54bb139e0efe9a unknown_commands=0
2026-12-03 15:00:20 UTC  DONE  all conditions hold
```
