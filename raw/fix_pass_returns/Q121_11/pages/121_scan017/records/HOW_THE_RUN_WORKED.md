# How the run worked: Q121_11_121_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_11_121_017

Page: cote 121, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:04 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-02 09:12:21 UTC  CROP  P01 P01_c01.jpg scan_box=429,149,787,248 size=700x194
2026-12-02 09:12:21 UTC  CROP  P02 P02_c01.jpg scan_box=398,339,507,437 size=700x629
2026-12-02 09:12:21 UTC  CROP  P03 P03_c01.jpg scan_box=573,352,884,468 size=700x261
2026-12-02 09:12:21 UTC  CROP  P04 P04_c01.jpg scan_box=754,455,890,536 size=700x417
2026-12-02 09:12:21 UTC  CROP  P05 P05_c01.jpg scan_box=1106,424,1410,543 size=700x274
2026-12-02 09:12:22 UTC  CROP  P06 P06_c01.jpg scan_box=265,592,354,649 size=700x448
2026-12-02 09:12:22 UTC  CROP  P07 P07_c01.jpg scan_box=1170,667,1363,740 size=700x265
2026-12-02 09:12:22 UTC  CROP  P09 P09_c01.jpg scan_box=1303,974,1545,1086 size=700x324
2026-12-02 09:12:22 UTC  CROP  P11 P11_c01.jpg scan_box=364,1213,976,1323 size=700x126
2026-12-02 09:12:22 UTC  CROP  P12 P12_c01.jpg scan_box=305,1415,700,1506 size=700x161
2026-12-02 09:12:22 UTC  CROP  P12 P12_c02.jpg scan_box=973,1411,1626,1524 size=700x121
2026-12-02 09:12:22 UTC  CROP  P14 P14_c01.jpg scan_box=840,1588,1026,1673 size=700x320
2026-12-02 09:12:23 UTC  CROP  P15 P15_c01.jpg scan_box=527,1655,680,1760 size=700x480
2026-12-02 09:12:23 UTC  CROP  P16 P16_c01.jpg scan_box=288,1775,643,1905 size=700x256
2026-12-02 09:12:23 UTC  CROP  P17 P17_c01.jpg scan_box=286,1906,397,2014 size=700x681
2026-12-02 09:12:23 UTC  CROP  P18 P18_c01.jpg scan_box=938,1903,1115,2004 size=700x399
2026-12-02 09:12:23 UTC  CROP  P22 P22_c01.jpg scan_box=323,2189,422,2274 size=700x601
2026-12-02 09:12:23 UTC  CROP  P24 P24_c01.jpg scan_box=1446,2265,1635,2334 size=700x256
2026-12-02 09:13:49 UTC  READINGS  places=17 letters=33 seen_sha256=053ddfff16347a8dc58c01cf0f4cd26bc40f44a0d442688c8033a6a3548e5266
2026-12-02 09:15:50 UTC  CROP  X01 X01_c01.jpg scan_box=291,1774,642,1905 size=700x261 on=G04
2026-12-02 09:15:50 UTC  CROP  P13 P13_c01.jpg scan_box=1191,1491,1551,1557 size=700x128 on=G04
2026-12-02 09:17:45 UTC  APPLY  places=17 changed=5 page_sha256=a62e2030e64ed28a5486b477e935aac91914f6a2007a6214a72137215adb6b8f answers_sha256=e389db7d7e572287cb9140fc68386dc28d70fbbc9d999e33858be7ece7c63c81 unknown_commands=0
2026-12-02 09:17:45 UTC  DONE  all conditions hold
2026-12-02 09:51:20 UTC  DONE  all conditions hold
```
