# How the run worked: Q57_37_57_280

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_37_57_280

Page: cote 57, scan 280. Written by tools/done.py from out/progress.log, 2026-12-03 14:43:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:33:47 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=34
2026-12-03 14:35:19 UTC  CROP  P01 P01_c01.jpg scan_box=474,48,556,134 size=667x700
2026-12-03 14:35:19 UTC  CROP  P03 P03_c01.jpg scan_box=1122,67,1280,152 size=700x377
2026-12-03 14:35:20 UTC  CROP  P04 P04_c01.jpg scan_box=287,180,366,239 size=700x523
2026-12-03 14:35:20 UTC  CROP  P05 P05_c01.jpg scan_box=617,273,892,357 size=700x214
2026-12-03 14:35:21 UTC  CROP  P06 P06_c01.jpg scan_box=1396,272,1497,357 size=700x589
2026-12-03 14:35:21 UTC  CROP  P08 P08_c01.jpg scan_box=741,352,961,425 size=700x232
2026-12-03 14:35:21 UTC  CROP  P11 P11_c01.jpg scan_box=613,567,825,706 size=700x459
2026-12-03 14:35:22 UTC  CROP  P12 P12_c01.jpg scan_box=569,672,921,758 size=700x171
2026-12-03 14:35:22 UTC  CROP  P13 P13_c01.jpg scan_box=1255,665,1427,742 size=700x313
2026-12-03 14:35:23 UTC  CROP  P15 P15_c01.jpg scan_box=520,752,822,837 size=700x197
2026-12-03 14:35:23 UTC  CROP  P16 P16_c01.jpg scan_box=826,752,1022,829 size=700x275
2026-12-03 14:35:24 UTC  CROP  P20 P20_c01.jpg scan_box=547,955,1009,1065 size=700x167
2026-12-03 14:35:24 UTC  CROP  P21 P21_c01.jpg scan_box=916,1048,1056,1139 size=700x455
2026-12-03 14:35:24 UTC  CROP  P23 P23_c01.jpg scan_box=1317,1070,1435,1136 size=700x392
2026-12-03 14:35:25 UTC  CROP  P25 P25_c01.jpg scan_box=774,1261,983,1328 size=700x224
2026-12-03 14:35:25 UTC  CROP  P26 P26_c01.jpg scan_box=934,1314,1180,1384 size=700x199
2026-12-03 14:35:26 UTC  CROP  P27 P27_c01.jpg scan_box=493,1335,937,1509 size=700x274
2026-12-03 14:35:26 UTC  CROP  P30 P30_c01.jpg scan_box=614,1670,731,1746 size=700x455
2026-12-03 14:35:26 UTC  CROP  P31 P31_c01.jpg scan_box=830,1742,988,1839 size=700x430
2026-12-03 14:35:27 UTC  CROP  P34 P34_c01.jpg scan_box=1243,2018,1616,2085 size=700x126
2026-12-03 14:36:43 UTC  CROP  P03 P03_c02.jpg scan_box=1020,52,1103,130 size=700x658
2026-12-03 14:36:44 UTC  CROP  P05 P05_c02.jpg scan_box=505,261,600,349 size=700x648
2026-12-03 14:36:44 UTC  CROP  P34 P34_c02.jpg scan_box=1243,2052,1615,2108 size=700x105
2026-12-03 14:37:31 UTC  READINGS  places=20 letters=40 seen_sha256=46d79a5d45e339745d7e90d677f3e2a635a003944dce9444e9bb471dbde0fd71
2026-12-03 14:41:05 UTC  CROP  X01 X01_c01.jpg scan_box=1486,2038,1604,2100 size=700x368 on=G04
2026-12-03 14:43:22 UTC  APPLY  places=20 changed=11 page_sha256=7ec051d0b4ed30a616145ebb4515ef7109ee644f474711f23bbe04c6187cb0d0 answers_sha256=ef38c0c3c57fedb5a481de4402b9e2bf8e9c7c4e2c8c3e5cf4a585035a226fd3 unknown_commands=0
2026-12-03 14:43:22 UTC  DONE  all conditions hold
2026-12-03 14:43:50 UTC  DONE  all conditions hold
```
