# How the run worked: Q19_12_19_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_12_19_067

Page: cote 19, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:55:43 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=30
2026-12-02 12:57:25 UTC  CROP  P01 P01_c01.jpg scan_box=947,53,1142,169 size=700x416
2026-12-02 12:57:26 UTC  CROP  P04 P04_c01.jpg scan_box=617,116,851,224 size=700x323
2026-12-02 12:57:27 UTC  CROP  P05 P05_c01.jpg scan_box=819,166,881,224 size=700x655
2026-12-02 12:57:27 UTC  CROP  P06 P06_c01.jpg scan_box=981,162,1473,246 size=700x120
2026-12-02 12:57:28 UTC  CROP  P07 P07_c01.jpg scan_box=433,232,726,285 size=700x127
2026-12-02 12:57:28 UTC  CROP  P08 P08_c01.jpg scan_box=806,219,1023,292 size=700x235
2026-12-02 12:57:29 UTC  CROP  P13 P13_c01.jpg scan_box=1283,331,1453,387 size=700x231
2026-12-02 12:57:29 UTC  CROP  P14 P14_c01.jpg scan_box=183,461,302,526 size=700x382
2026-12-02 12:57:29 UTC  CROP  P15 P15_c01.jpg scan_box=603,463,795,539 size=700x277
2026-12-02 12:57:30 UTC  CROP  P16 P16_c01.jpg scan_box=186,617,239,652 size=700x462
2026-12-02 12:57:30 UTC  CROP  P17 P17_c01.jpg scan_box=62,659,416,738 size=700x156 on=page.jpg
2026-12-02 12:57:30 UTC  CROP  P18 P18_c01.jpg scan_box=307,823,496,942 size=700x441
2026-12-02 12:57:31 UTC  CROP  P18 P18_c02.jpg scan_box=1044,820,1394,908 size=700x176
2026-12-02 12:57:31 UTC  CROP  P19 P19_c01.jpg scan_box=701,1056,1188,1168 size=700x161
2026-12-02 12:57:31 UTC  CROP  P19 P19_c02.jpg scan_box=1219,1008,1682,1163 size=700x234
2026-12-02 12:57:32 UTC  CROP  P19 P19_c03.jpg scan_box=1297,1134,1711,1343 size=700x353
2026-12-02 12:57:32 UTC  CROP  P19 P19_c04.jpg scan_box=738,1402,1190,1537 size=700x209
2026-12-02 12:57:33 UTC  CROP  P20 P20_c01.jpg scan_box=417,1541,800,1613 size=700x132
2026-12-02 12:57:33 UTC  CROP  P21 P21_c01.jpg scan_box=816,1544,1044,1631 size=700x267
2026-12-02 12:57:33 UTC  CROP  P26 P26_c01.jpg scan_box=1371,1678,1671,1758 size=700x187
2026-12-02 12:57:34 UTC  CROP  P27 P27_c01.jpg scan_box=407,1805,520,1886 size=700x502
2026-12-02 12:57:34 UTC  CROP  P28 P28_c01.jpg scan_box=851,1767,972,1843 size=700x440
2026-12-02 12:57:35 UTC  CROP  P30 P30_c01.jpg scan_box=607,1869,807,1951 size=700x287
2026-12-02 12:57:35 UTC  CROP  P32 P32_c01.jpg scan_box=35,235,159,322 size=700x491 on=G01
2026-12-02 12:57:35 UTC  CROP  P33 P33_c01.jpg scan_box=207,1231,658,1494 size=700x408
2026-12-02 12:57:35 UTC  CROP  P33 P33_c02.jpg scan_box=25,1399,416,1743 size=700x616
2026-12-02 12:57:36 UTC  CROP  P33 P33_c03.jpg scan_box=23,1624,266,1861 size=700x683
2026-12-02 13:00:52 UTC  READINGS  places=25 letters=48 seen_sha256=6c984a73c847784ce424b1a031dbc5dd10db7926536f305fe55e52c66c0538b1
2026-12-02 13:02:01 UTC  CROP  P22 P22_c01.jpg scan_box=248,1652,374,1715 size=700x350
2026-12-02 13:02:01 UTC  CROP  P19 P19_c05.jpg scan_box=1137,1089,1309,1164 size=700x305
2026-12-02 13:02:01 UTC  CROP  X01 X01_c01.jpg scan_box=624,80,770,163 size=700x398 on=G01
2026-12-02 13:02:01 UTC  CROP  X02 X02_c01.jpg scan_box=866,165,995,226 size=700x331 on=G01
2026-12-02 13:02:01 UTC  CROP  X03 X03_c01.jpg scan_box=769,218,945,291 size=700x290 on=G01
2026-12-02 13:02:01 UTC  CROP  X04 X04_c01.jpg scan_box=1309,318,1481,389 size=700x289 on=G01
2026-12-02 13:09:00 UTC  APPLY-STOPPED  out/extra.tsv, row 2: the text under `before` stands 2 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 13:09:39 UTC  APPLY  places=25 changed=14 page_sha256=eb602612ac752a4651d569f86199aee94f2ee9e5e0c0c94308df90fc6498863e answers_sha256=f8d033955ae336682d052408b506ab3624833e5f80deac8cd9d7880d7a635bbf unknown_commands=0
2026-12-02 13:09:39 UTC  DONE  all conditions hold
2026-12-02 13:27:20 UTC  DONE  all conditions hold
```
