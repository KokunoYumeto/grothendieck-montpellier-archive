# How the run worked: Q135_07_135_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_07_135_042

Page: cote 135, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 9 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:23 UTC  PLACES  places=17 pictures=9 his=0 placed_by_map=43
2026-12-02 11:40:58 UTC  CROP  P24 P24_c01.jpg scan_box=1024,1124,1143,1187 size=700x371
2026-12-02 11:40:58 UTC  CROP  P42 P42_c01.jpg scan_box=948,2061,1030,2122 size=700x521
2026-12-02 11:40:59 UTC  CROP  P02 P02_c01.jpg scan_box=255,270,356,316 size=700x319
2026-12-02 11:40:59 UTC  CROP  P07 P07_c01.jpg scan_box=683,371,801,426 size=700x326
2026-12-02 11:40:59 UTC  CROP  P15 P15_c01.jpg scan_box=449,742,580,823 size=700x433
2026-12-02 11:40:59 UTC  CROP  P16 P16_c01.jpg scan_box=719,767,806,815 size=700x386
2026-12-02 11:40:59 UTC  CROP  P21 P21_c01.jpg scan_box=1414,976,1602,1033 size=700x212
2026-12-02 11:41:00 UTC  CROP  P28 P28_c01.jpg scan_box=254,1278,460,1340 size=700x211
2026-12-02 11:41:00 UTC  CROP  P29 P29_c01.jpg scan_box=527,1279,794,1354 size=700x197
2026-12-02 11:41:00 UTC  CROP  P31 P31_c01.jpg scan_box=1039,1294,1135,1346 size=700x379
2026-12-02 11:41:00 UTC  CROP  P32 P32_c01.jpg scan_box=743,1349,820,1404 size=700x500
2026-12-02 11:41:01 UTC  CROP  P33 P33_c01.jpg scan_box=1236,1343,1300,1401 size=700x634
2026-12-02 11:41:01 UTC  CROP  P34 P34_c01.jpg scan_box=1176,1405,1509,1459 size=700x114
2026-12-02 11:41:01 UTC  CROP  P36 P36_c01.jpg scan_box=251,1716,393,1769 size=700x261
2026-12-02 11:41:01 UTC  CROP  P38 P38_c01.jpg scan_box=1472,1778,1599,1831 size=700x292
2026-12-02 11:42:59 UTC  READINGS  places=17 letters=34 seen_sha256=7758cfde54cee0f3957b22b2da78c97dbebb90004629f379c23a53daaa015dfa
2026-12-02 11:44:31 UTC  CROP  X01 X01_c01.jpg scan_box=519,1874,1079,1938 size=700x80 on=page.jpg
2026-12-02 11:46:17 UTC  APPLY  places=17 changed=3 page_sha256=e7aca128a97239a82c8d1ed3328e5ca3aa9fccbce95725f78dfa031b0234a549 answers_sha256=38457fdf9574d5f004d9b284a164b9fb07e94e8fbcd8dbb0026aeebcd3aacfab unknown_commands=0
2026-12-02 11:46:18 UTC  DONE  all conditions hold
2026-12-02 12:14:17 UTC  DONE  all conditions hold
2026-12-02 12:15:19 UTC  DONE  all conditions hold
```
