# How the run worked: Q31_05_31_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_05_31_081

Page: cote 31, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:47:50 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=29
2026-12-02 08:49:31 UTC  CROP  P01 P01_c01.jpg scan_box=102,64,370,161 size=700x253
2026-12-02 08:49:32 UTC  CROP  P01 P01_c02.jpg scan_box=209,160,277,341 size=263x700
2026-12-02 08:49:32 UTC  CROP  P02 P02_c01.jpg scan_box=1379,47,1624,140 size=700x266
2026-12-02 08:49:32 UTC  CROP  P04 P04_c01.jpg scan_box=971,186,1301,273 size=700x185
2026-12-02 08:49:32 UTC  CROP  P05 P05_c01.jpg scan_box=678,270,1092,343 size=700x123
2026-12-02 08:49:32 UTC  CROP  P06 P06_c01.jpg scan_box=925,356,1158,442 size=700x258
2026-12-02 08:49:32 UTC  CROP  P07 P07_c01.jpg scan_box=1358,297,1666,457 size=700x364
2026-12-02 08:49:32 UTC  CROP  P09 P09_c01.jpg scan_box=1134,484,1613,574 size=700x132
2026-12-02 08:49:33 UTC  CROP  P10 P10_c01.jpg scan_box=812,596,1091,683 size=700x218
2026-12-02 08:49:33 UTC  CROP  P10 P10_c02.jpg scan_box=1094,594,1519,668 size=700x122
2026-12-02 08:49:33 UTC  CROP  P11 P11_c01.jpg scan_box=387,699,989,783 size=700x98
2026-12-02 08:49:33 UTC  CROP  P11 P11_c02.jpg scan_box=1192,697,1638,781 size=700x132
2026-12-02 08:49:33 UTC  CROP  P13 P13_c01.jpg scan_box=922,829,1482,921 size=700x115
2026-12-02 08:49:33 UTC  CROP  P14 P14_c01.jpg scan_box=586,1089,807,1163 size=700x234
2026-12-02 08:49:34 UTC  CROP  P15 P15_c01.jpg scan_box=1356,1087,1513,1151 size=700x285
2026-12-02 08:49:34 UTC  CROP  P16 P16_c01.jpg scan_box=337,1199,525,1278 size=700x294
2026-12-02 08:49:34 UTC  CROP  P18 P18_c01.jpg scan_box=1367,1135,1561,1261 size=700x455
2026-12-02 08:49:34 UTC  CROP  P20 P20_c01.jpg scan_box=883,1257,1573,1395 size=700x140
2026-12-02 08:49:34 UTC  CROP  P20 P20_c02.jpg scan_box=59,1322,604,1506 size=700x236
2026-12-02 08:49:34 UTC  CROP  P21 P21_c01.jpg scan_box=1097,1515,1515,1601 size=700x144
2026-12-02 08:49:34 UTC  CROP  P24 P24_c01.jpg scan_box=733,1720,939,1777 size=700x194
2026-12-02 08:49:35 UTC  CROP  P25 P25_c01.jpg scan_box=847,1782,1055,1860 size=700x262
2026-12-02 08:49:35 UTC  CROP  P26 P26_c01.jpg scan_box=447,1882,699,1977 size=700x264
2026-12-02 08:49:35 UTC  CROP  P27 P27_c01.jpg scan_box=560,1862,684,1928 size=700x373
2026-12-02 08:49:35 UTC  CROP  P28 P28_c01.jpg scan_box=793,1938,1070,2044 size=700x268
2026-12-02 08:49:35 UTC  CROP  P29 P29_c01.jpg scan_box=1125,1962,1419,2026 size=700x152
2026-12-02 08:49:35 UTC  CROP  P30 P30_c01.jpg scan_box=24,577,343,930 size=633x700 on=G02
2026-12-02 08:49:36 UTC  CROP  P32 P32_c01.jpg scan_box=51,1323,619,1510 size=700x230 on=G03
2026-12-02 08:57:10 UTC  CROP  P13 P13_c02.jpg scan_box=628,973,1042,1065 size=700x156 on=G02
2026-12-02 08:57:49 UTC  READINGS  places=26 letters=50 seen_sha256=c058e20ba8f4382ab0b03566be5a9d5c85046bed93cd608747efe5a835995d9b
2026-12-02 08:58:46 UTC  CROP  X01 X01_c01.jpg scan_box=927,835,989,910 size=579x700 on=G02
2026-12-02 09:01:40 UTC  APPLY  places=26 changed=11 page_sha256=2997981bb3b9cfcda36e84ab9c4b7cc54bdb838599ff49d4493946fd88229c5b answers_sha256=f1eac2fb5207651167344c63ce48ecd65728064147ba769a7e1396835d66695c unknown_commands=0
2026-12-02 09:01:41 UTC  DONE  all conditions hold
2026-12-02 09:03:05 UTC  DONE  all conditions hold
```
