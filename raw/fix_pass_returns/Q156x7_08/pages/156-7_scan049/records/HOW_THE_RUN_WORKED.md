# How the run worked: Q156x7_08_156-7_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_08_156-7_049

Page: cote 156-7, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 12:22:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 6 |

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
2026-12-03 12:13:19 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=30
2026-12-03 12:15:12 UTC  CROP  P01 P01_c01.jpg scan_box=1048,87,1232,154 size=700x255
2026-12-03 12:15:12 UTC  CROP  P02 P02_c01.jpg scan_box=1234,155,1485,225 size=700x195
2026-12-03 12:15:12 UTC  CROP  P04 P04_c01.jpg scan_box=623,422,799,519 size=700x386
2026-12-03 12:15:12 UTC  CROP  P05 P05_c01.jpg scan_box=1095,508,1362,672 size=700x430
2026-12-03 12:15:13 UTC  CROP  P05 P05_c02.jpg scan_box=965,650,1367,748 size=700x171
2026-12-03 12:15:13 UTC  CROP  P07 P07_c01.jpg scan_box=1477,735,1620,796 size=700x299
2026-12-03 12:15:13 UTC  CROP  P08 P08_c01.jpg scan_box=304,919,535,990 size=700x215
2026-12-03 12:15:13 UTC  CROP  P09 P09_c01.jpg scan_box=1107,963,1573,1034 size=700x107
2026-12-03 12:15:13 UTC  CROP  P11 P11_c01.jpg scan_box=1152,1117,1350,1192 size=700x265
2026-12-03 12:15:13 UTC  CROP  P11 P11_c02.jpg scan_box=500,1087,684,1212 size=700x476
2026-12-03 12:15:13 UTC  CROP  P14 P14_c01.jpg scan_box=590,1275,811,1334 size=700x187
2026-12-03 12:15:14 UTC  CROP  P18 P18_c01.jpg scan_box=997,1442,1558,1523 size=700x101
2026-12-03 12:15:14 UTC  CROP  P19 P19_c01.jpg scan_box=1127,1518,1367,1610 size=700x268
2026-12-03 12:15:14 UTC  CROP  P20 P20_c01.jpg scan_box=1396,1528,1500,1580 size=700x350
2026-12-03 12:15:14 UTC  CROP  P22 P22_c01.jpg scan_box=918,1584,1378,1651 size=700x102
2026-12-03 12:15:14 UTC  CROP  P23 P23_c01.jpg scan_box=1422,1648,1654,1726 size=700x235
2026-12-03 12:15:14 UTC  CROP  P24 P24_c01.jpg scan_box=337,1780,578,1876 size=700x279
2026-12-03 12:15:14 UTC  CROP  P25 P25_c01.jpg scan_box=584,1897,703,1990 size=700x547
2026-12-03 12:15:15 UTC  CROP  P26 P26_c01.jpg scan_box=732,1894,899,1962 size=700x285
2026-12-03 12:15:15 UTC  CROP  P27 P27_c01.jpg scan_box=724,2026,833,2108 size=700x527
2026-12-03 12:15:15 UTC  CROP  P27 P27_c02.jpg scan_box=883,2136,1243,2230 size=700x183
2026-12-03 12:15:15 UTC  CROP  P29 P29_c01.jpg scan_box=1140,2245,1312,2319 size=700x301
2026-12-03 12:16:24 UTC  READINGS  places=21 letters=40 seen_sha256=3caddc97b4407a7f3ce26b29aa4fe12228b1d43cb33942b676d094b9742fe09b
2026-12-03 12:18:03 UTC  CROP  P18 P18_c02.jpg scan_box=1031,1524,1158,1596 size=700x397
2026-12-03 12:18:03 UTC  CROP  P23 P23_c02.jpg scan_box=1510,1607,1664,1721 size=700x518
2026-12-03 12:18:03 UTC  CROP  P27 P27_c03.jpg scan_box=935,2033,1045,2118 size=700x541
2026-12-03 12:21:13 UTC  APPLY  places=21 changed=9 page_sha256=c342d7aeb4f521510d04efcaf3c7d9c285069d5e3821fad894c5229aed72cbbb answers_sha256=a1dd7d1110db36546d07a6890749865c4af597ea45fea4c8e7783624904c354b unknown_commands=0
2026-12-03 12:21:13 UTC  DONE  all conditions hold
2026-12-03 12:22:05 UTC  DONE  all conditions hold
```
