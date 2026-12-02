# How the run worked: Q1_39_1_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_39_1_021

Page: cote 1, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:38:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:12:39 UTC  PLACES  places=23 pictures=8 his=0 placed_by_map=41
2026-12-02 09:14:39 UTC  CROP  P04 P04_c01.jpg scan_box=194,267,809,351 size=700x96
2026-12-02 09:14:39 UTC  CROP  P06 P06_c01.jpg scan_box=1074,429,1261,495 size=700x247
2026-12-02 09:14:39 UTC  CROP  P07 P07_c01.jpg scan_box=284,536,634,609 size=700x146
2026-12-02 09:14:40 UTC  CROP  P08 P08_c01.jpg scan_box=802,534,877,598 size=700x597
2026-12-02 09:14:40 UTC  CROP  P09 P09_c01.jpg scan_box=984,544,1265,607 size=700x157
2026-12-02 09:14:40 UTC  CROP  P10 P10_c01.jpg scan_box=1495,542,1646,601 size=700x274
2026-12-02 09:14:40 UTC  CROP  P11 P11_c01.jpg scan_box=1314,593,1742,687 size=700x154
2026-12-02 09:14:40 UTC  CROP  P12 P12_c01.jpg scan_box=661,682,1261,777 size=700x111
2026-12-02 09:14:40 UTC  CROP  P13 P13_c01.jpg scan_box=1465,739,1748,830 size=700x225
2026-12-02 09:14:41 UTC  CROP  P14 P14_c01.jpg scan_box=1070,763,1319,844 size=700x228
2026-12-02 09:14:41 UTC  CROP  P24 P24_c01.jpg scan_box=1218,1312,1529,1433 size=700x272
2026-12-02 09:14:41 UTC  CROP  P25 P25_c01.jpg scan_box=531,1520,905,1613 size=700x174
2026-12-02 09:14:41 UTC  CROP  P27 P27_c01.jpg scan_box=1173,1539,1481,1629 size=700x205
2026-12-02 09:14:41 UTC  CROP  P29 P29_c01.jpg scan_box=1137,1693,1664,1792 size=700x131
2026-12-02 09:14:41 UTC  CROP  P30 P30_c01.jpg scan_box=626,1887,793,1969 size=700x344
2026-12-02 09:14:41 UTC  CROP  P32 P32_c01.jpg scan_box=1327,1872,1416,1954 size=700x645
2026-12-02 09:14:42 UTC  CROP  P33 P33_c01.jpg scan_box=1219,1999,1437,2088 size=700x286
2026-12-02 09:14:42 UTC  CROP  P34 P34_c01.jpg scan_box=1548,1999,1707,2096 size=700x427
2026-12-02 09:14:42 UTC  CROP  P40 P40_c01.jpg scan_box=998,2282,1316,2366 size=700x185
2026-12-02 09:14:42 UTC  CROP  P41 P41_c01.jpg scan_box=1391,2475,1639,2569 size=700x265
2026-12-02 09:14:42 UTC  CROP  P42 P42_c01.jpg scan_box=12,1072,279,1437 size=512x700 on=page.jpg
2026-12-02 09:17:17 UTC  READINGS  places=23 letters=46 seen_sha256=d178decf2009a9768a83c253b349bd7f0768e9f3ad9b1e00cfb3d31fbc5ef247
2026-12-02 09:19:11 UTC  CROP  P14 P14_c02.jpg scan_box=809,916,1734,989 size=700x55
2026-12-02 09:19:11 UTC  CROP  P27 P27_c02.jpg scan_box=1392,1545,1535,1633 size=700x431
2026-12-02 09:19:12 UTC  CROP  P32 P32_c02.jpg scan_box=1004,1878,1372,1982 size=700x198 on=G06
2026-12-02 09:19:12 UTC  CROP  X01 X01_c01.jpg scan_box=174,16,440,102 size=700x226 on=G01
2026-12-02 09:19:12 UTC  CROP  X02 X02_c01.jpg scan_box=1544,727,1751,830 size=700x348 on=G03
2026-12-02 09:21:33 UTC  CROP  P12 P12_c02.jpg scan_box=204,654,417,740 size=700x283 on=G02
2026-12-02 09:21:33 UTC  CROP  X01 X01_c02.jpg scan_box=1540,726,1751,830 size=700x345 on=G03
2026-12-02 09:21:33 UTC  CROP  P14 P14_c03.jpg scan_box=1056,911,1315,966 size=700x149 on=G03
2026-12-02 09:24:12 UTC  APPLY  places=23 changed=17 page_sha256=bd015bc5263aa1bfa1ae37bbfbbdf0eac9212e609237c60b23ced1b8e94d6f1a answers_sha256=6a3082671ed5ac1ad7f5977eec645549ca043de58f256b4c1370e23203c4fb4a unknown_commands=0
2026-12-02 09:24:12 UTC  DONE  all conditions hold
2026-12-02 09:38:42 UTC  DONE  all conditions hold
```
