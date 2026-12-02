# How the run worked: Q91_11_91_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_11_91_071

Page: cote 91, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:22:21 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=24
2026-12-02 12:23:47 UTC  CROP  P01 P01_c01.jpg scan_box=1385,247,1696,335 size=700x198
2026-12-02 12:23:47 UTC  CROP  P04 P04_c01.jpg scan_box=1071,554,1466,672 size=700x209
2026-12-02 12:23:48 UTC  CROP  P06 P06_c01.jpg scan_box=589,886,866,1017 size=700x331
2026-12-02 12:23:48 UTC  CROP  P09 P09_c01.jpg scan_box=794,1050,920,1100 size=700x278
2026-12-02 12:23:48 UTC  CROP  P12 P12_c01.jpg scan_box=848,1142,1026,1235 size=700x366
2026-12-02 12:23:49 UTC  CROP  P13 P13_c01.jpg scan_box=620,1261,916,1347 size=700x203
2026-12-02 12:23:49 UTC  CROP  P14 P14_c01.jpg scan_box=1432,1184,1715,1329 size=700x359
2026-12-02 12:23:49 UTC  CROP  P15 P15_c01.jpg scan_box=736,1375,813,1454 size=682x700
2026-12-02 12:23:49 UTC  CROP  P16 P16_c01.jpg scan_box=416,1490,615,1591 size=700x355
2026-12-02 12:23:49 UTC  CROP  P17 P17_c01.jpg scan_box=849,1504,1124,1573 size=700x176
2026-12-02 12:23:50 UTC  CROP  P18 P18_c01.jpg scan_box=1160,1483,1415,1579 size=700x264
2026-12-02 12:23:50 UTC  CROP  P19 P19_c01.jpg scan_box=444,1606,551,1694 size=700x576
2026-12-02 12:23:50 UTC  CROP  P21 P21_c01.jpg scan_box=559,1824,868,1904 size=700x181
2026-12-02 12:23:51 UTC  CROP  P24 P24_c01.jpg scan_box=829,2012,1057,2075 size=700x193
2026-12-02 12:23:51 UTC  CROP  P26 P26_c01.jpg scan_box=35,2104,135,2200 size=700x672
2026-12-02 12:25:21 UTC  READINGS  places=15 letters=29 seen_sha256=2ac668cfdb2b81ea0e1ace0433f3c67a891602125a20fb036890bf0efddc9c6f
2026-12-02 12:26:52 UTC  CROP  P14 P14_c02.jpg scan_box=1015,1202,1282,1282 size=700x210
2026-12-02 12:28:28 UTC  APPLY  places=15 changed=6 page_sha256=fd630ee0f57939d034da9de1285bb69f3bc964f5d02569ba4fa826cf2b5c2afb answers_sha256=2497fd0397c67969297ac912413b8e49a23701f05f99e772ae732b0b1fe3bba1 unknown_commands=0
2026-12-02 12:28:28 UTC  DONE  all conditions hold
2026-12-02 12:57:55 UTC  DONE  all conditions hold
2026-12-02 13:00:30 UTC  DONE  all conditions hold
```
