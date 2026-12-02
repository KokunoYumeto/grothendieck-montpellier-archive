# How the run worked: Q14_12_14_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_12_14_041

Page: cote 14, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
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
| INK | 6 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:52:43 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=28
2026-12-02 12:54:04 UTC  CROP  P02 P02_c01.jpg scan_box=701,196,766,263 size=679x700
2026-12-02 12:54:05 UTC  CROP  P03 P03_c01.jpg scan_box=962,199,1166,273 size=700x254
2026-12-02 12:54:05 UTC  CROP  P04 P04_c01.jpg scan_box=1359,142,1497,291 size=648x700
2026-12-02 12:54:05 UTC  CROP  P09 P09_c01.jpg scan_box=392,689,470,772 size=658x700
2026-12-02 12:54:05 UTC  CROP  P11 P11_c01.jpg scan_box=531,757,865,870 size=700x237
2026-12-02 12:54:06 UTC  CROP  P13 P13_c01.jpg scan_box=780,843,978,975 size=700x467
2026-12-02 12:54:06 UTC  CROP  P15 P15_c01.jpg scan_box=1333,834,1666,943 size=700x229
2026-12-02 12:54:06 UTC  CROP  P16 P16_c01.jpg scan_box=933,942,1341,1063 size=700x208
2026-12-02 12:54:06 UTC  CROP  P17 P17_c01.jpg scan_box=262,1094,459,1182 size=700x313
2026-12-02 12:54:07 UTC  CROP  P21 P21_c01.jpg scan_box=533,1382,796,1472 size=700x240
2026-12-02 12:54:07 UTC  CROP  P22 P22_c01.jpg scan_box=1177,1425,1464,1513 size=700x215
2026-12-02 12:54:07 UTC  CROP  P23 P23_c01.jpg scan_box=747,1580,1068,1662 size=700x179
2026-12-02 12:54:07 UTC  CROP  P24 P24_c01.jpg scan_box=1461,1466,1662,1605 size=700x484
2026-12-02 12:54:07 UTC  CROP  P25 P25_c01.jpg scan_box=297,1713,421,1800 size=700x491
2026-12-02 12:54:08 UTC  CROP  P26 P26_c01.jpg scan_box=810,1636,1163,1731 size=700x188
2026-12-02 12:54:08 UTC  CROP  P28 P28_c01.jpg scan_box=1336,1738,1609,1851 size=700x290 on=G04
2026-12-02 12:54:08 UTC  CROP  P28 P28_c02.jpg scan_box=324,1999,821,2060 size=700x86
2026-12-02 12:54:08 UTC  CROP  P29 P29_c01.jpg scan_box=15,1115,339,1451 size=675x700 on=page.jpg
2026-12-02 12:55:26 UTC  READINGS  places=17 letters=34 seen_sha256=b5d160e46c5e5f72d37e3c7073aebea48499b104d0b1fb5e06f9b0ab41f38dee
2026-12-02 12:57:23 UTC  CROP  P06 P06_c01.jpg scan_box=535,366,1048,456 size=700x123 on=G01
2026-12-02 12:58:55 UTC  APPLY  places=17 changed=7 page_sha256=458f272bfda8b439a63b524c3f1ba023a14fe6d44f4b3ac3217f2f9c444a6c84 answers_sha256=b2df5d19bb9029f4c932c804711b7366416644ab85b9bde6c53912a1711b6b1b unknown_commands=0
2026-12-02 12:58:55 UTC  DONE  all conditions hold
2026-12-02 13:05:53 UTC  DONE  all conditions hold
```
