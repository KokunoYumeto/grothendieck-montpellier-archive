# How the run worked: Q57_29_57_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_29_57_164

Page: cote 57, scan 164. Written by tools/done.py from out/progress.log, 2026-12-03 15:03:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:58:58 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=12
2026-12-03 14:59:47 UTC  CROP  P01 P01_c01.jpg scan_box=522,49,964,328 size=700x442
2026-12-03 14:59:47 UTC  CROP  P01 P01_c02.jpg scan_box=513,379,631,499 size=688x700
2026-12-03 14:59:47 UTC  CROP  P03 P03_c01.jpg scan_box=723,642,925,719 size=700x267 on=G01
2026-12-03 14:59:48 UTC  CROP  P04 P04_c01.jpg scan_box=485,767,715,887 size=700x365
2026-12-03 14:59:48 UTC  CROP  P04 P04_c02.jpg scan_box=743,785,936,874 size=700x323
2026-12-03 14:59:48 UTC  CROP  P05 P05_c01.jpg scan_box=477,957,779,1070 size=700x262
2026-12-03 14:59:48 UTC  CROP  P05 P05_c02.jpg scan_box=827,952,1090,1067 size=700x306
2026-12-03 14:59:49 UTC  CROP  P06 P06_c01.jpg scan_box=379,1099,507,1226 size=700x695
2026-12-03 14:59:49 UTC  CROP  P07 P07_c01.jpg scan_box=573,1098,671,1222 size=553x700
2026-12-03 14:59:49 UTC  CROP  P08 P08_c01.jpg scan_box=746,1092,920,1220 size=700x515
2026-12-03 14:59:49 UTC  CROP  P09 P09_c01.jpg scan_box=1308,1065,1579,1195 size=700x336 on=page.jpg
2026-12-03 14:59:49 UTC  CROP  P10 P10_c01.jpg scan_box=431,1278,908,1391 size=700x166
2026-12-03 14:59:50 UTC  CROP  P11 P11_c01.jpg scan_box=597,1444,1096,1568 size=700x174 on=G02
2026-12-03 14:59:50 UTC  CROP  P11 P11_c02.jpg scan_box=1197,1441,1428,1558 size=700x355 on=G02
2026-12-03 14:59:50 UTC  CROP  P12 P12_c01.jpg scan_box=801,1797,1013,1897 size=700x330
2026-12-03 14:59:50 UTC  CROP  P12 P12_c02.jpg scan_box=1323,1787,1528,1892 size=700x359
2026-12-03 14:59:50 UTC  CROP  P12 P12_c03.jpg scan_box=1552,1729,1686,1905 size=533x700 on=page.jpg
2026-12-03 14:59:51 UTC  CROP  P13 P13_c01.jpg scan_box=805,1892,1251,2017 size=700x196 on=G03
2026-12-03 14:59:51 UTC  CROP  P13 P13_c02.jpg scan_box=865,2005,1395,2112 size=700x141 on=G03
2026-12-03 14:59:51 UTC  CROP  P14 P14_c01.jpg scan_box=1395,1873,1656,2135 size=697x700 on=G03
2026-12-03 15:00:41 UTC  READINGS  places=13 letters=24 seen_sha256=3599a0c51c6130b333e35abbf103d0f117f00826de86351557101fd76118a8cd
2026-12-03 15:01:33 UTC  CROP  P04 P04_c03.jpg scan_box=214,794,387,875 size=700x328
2026-12-03 15:01:34 UTC  CROP  X01 X01_c01.jpg scan_box=299,123,394,277 size=432x700 on=G01
2026-12-03 15:03:50 UTC  APPLY  places=13 changed=7 page_sha256=a8ebe54a82d2ec47178944adeb1c754d63948baeec391c4ada1df17e342fbf5a answers_sha256=6c69292ad13a3faba034b5627726229e60ce8f0d06321fbd245b6d1eb8798289 unknown_commands=0
2026-12-03 15:03:50 UTC  DONE  all conditions hold
```
