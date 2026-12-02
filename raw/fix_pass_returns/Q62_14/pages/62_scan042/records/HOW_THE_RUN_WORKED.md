# How the run worked: Q62_14_62_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_14_62_042

Page: cote 62, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 13:22:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:10:19 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=25
2026-12-02 13:12:22 UTC  CROP  P01 P01_c01.jpg scan_box=195,265,415,345 size=700x255
2026-12-02 13:12:22 UTC  CROP  P03 P03_c01.jpg scan_box=1479,177,1618,275 size=700x494
2026-12-02 13:12:22 UTC  CROP  P04 P04_c01.jpg scan_box=520,535,977,617 size=700x126
2026-12-02 13:12:22 UTC  CROP  P07 P07_c01.jpg scan_box=882,743,988,816 size=700x482
2026-12-02 13:12:22 UTC  CROP  P09 P09_c01.jpg scan_box=1244,813,1611,946 size=700x254
2026-12-02 13:12:23 UTC  CROP  P11 P11_c01.jpg scan_box=1360,951,1435,1022 size=700x663
2026-12-02 13:12:23 UTC  CROP  P12 P12_c01.jpg scan_box=1036,1020,1312,1137 size=700x297
2026-12-02 13:12:23 UTC  CROP  P13 P13_c01.jpg scan_box=1341,1056,1425,1133 size=700x642
2026-12-02 13:12:23 UTC  CROP  P18 P18_c01.jpg scan_box=1020,1371,1413,1449 size=700x139
2026-12-02 13:12:23 UTC  CROP  P20 P20_c01.jpg scan_box=575,1725,1018,1813 size=700x139
2026-12-02 13:12:24 UTC  CROP  P21 P21_c01.jpg scan_box=569,1956,667,2036 size=700x571
2026-12-02 13:12:24 UTC  CROP  P23 P23_c01.jpg scan_box=1001,1958,1261,2033 size=700x202
2026-12-02 13:12:24 UTC  CROP  P24 P24_c01.jpg scan_box=294,2058,459,2138 size=700x339
2026-12-02 13:12:24 UTC  CROP  P25 P25_c01.jpg scan_box=622,2022,898,2135 size=700x287
2026-12-02 13:14:31 UTC  READINGS  places=14 letters=27 seen_sha256=b84b0e6456a7bf45fe4bb99a24ef1cba9dd9d4ecb160cf77802f04e7bfcb7580
2026-12-02 13:16:51 UTC  CROP  P03 P03_c02.jpg scan_box=1052,317,1614,400 size=700x103 on=G01
2026-12-02 13:16:51 UTC  CROP  P25 P25_c02.jpg scan_box=966,2024,1582,2134 size=700x125
2026-12-02 13:16:52 UTC  CROP  X01 X01_c01.jpg scan_box=241,962,608,1048 size=700x164 on=G03
2026-12-02 13:18:31 UTC  CROP  X02 X02_c01.jpg scan_box=606,1386,690,1452 size=700x550 on=G03
2026-12-02 13:20:50 UTC  APPLY  places=14 changed=11 page_sha256=323e8efb14e7e9631195de1c503a7f76aab60f2121182898d135a36f71bd8d42 answers_sha256=c6284aa9d302133009860cf27b7d5e4df917591ef5821c198d375cbb61de6cfb unknown_commands=0
2026-12-02 13:20:50 UTC  DONE  all conditions hold
2026-12-02 13:22:09 UTC  DONE  all conditions hold
```
