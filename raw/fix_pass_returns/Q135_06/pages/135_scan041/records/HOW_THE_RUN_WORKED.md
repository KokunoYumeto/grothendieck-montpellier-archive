# How the run worked: Q135_06_135_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_06_135_041

Page: cote 135, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:10 UTC  PLACES  places=16 pictures=9 his=0 placed_by_map=50
2026-12-02 09:05:06 UTC  CROP  P01 P01_c01.jpg scan_box=526,105,607,161 size=700x484
2026-12-02 09:05:06 UTC  CROP  P02 P02_c01.jpg scan_box=616,162,731,212 size=700x304
2026-12-02 09:05:07 UTC  CROP  P03 P03_c01.jpg scan_box=705,212,803,272 size=700x429
2026-12-02 09:05:07 UTC  CROP  P04 P04_c01.jpg scan_box=1408,198,1572,264 size=700x282
2026-12-02 09:05:07 UTC  CROP  P08 P08_c01.jpg scan_box=245,603,524,666 size=700x158
2026-12-02 09:05:07 UTC  CROP  P14 P14_c01.jpg scan_box=557,812,670,868 size=700x347
2026-12-02 09:05:07 UTC  CROP  P33 P33_c01.jpg scan_box=875,1456,952,1511 size=700x500
2026-12-02 09:05:07 UTC  CROP  P34 P34_c01.jpg scan_box=877,1454,1089,1508 size=700x178
2026-12-02 09:05:08 UTC  CROP  P35 P35_c01.jpg scan_box=602,1546,1152,1624 size=700x99
2026-12-02 09:05:08 UTC  CROP  P39 P39_c01.jpg scan_box=785,1806,928,1855 size=700x240
2026-12-02 09:05:08 UTC  CROP  P40 P40_c01.jpg scan_box=461,1853,930,1939 size=700x128
2026-12-02 09:05:08 UTC  CROP  P41 P41_c01.jpg scan_box=252,1931,453,1997 size=700x230
2026-12-02 09:05:08 UTC  CROP  P42 P42_c01.jpg scan_box=649,1925,712,2001 size=580x700
2026-12-02 09:05:08 UTC  CROP  P44 P44_c01.jpg scan_box=1257,1980,1361,2046 size=700x444
2026-12-02 09:05:09 UTC  CROP  P47 P47_c01.jpg scan_box=371,2144,416,2198 size=583x700
2026-12-02 09:05:09 UTC  CROP  P48 P48_c01.jpg scan_box=407,2142,465,2199 size=700x688
2026-12-02 09:06:47 UTC  READINGS  places=16 letters=32 seen_sha256=a83f1969acc8e7a3bb0419561eee864ca70b30d66553034cd44413d34ffbafaa
2026-12-02 09:08:18 UTC  CROP  P16 P16_c01.jpg scan_box=761,813,942,874 size=700x236 on=G03
2026-12-02 09:08:18 UTC  CROP  P05 P05_c01.jpg scan_box=729,417,799,489 size=681x700 on=G02
2026-12-02 09:09:24 UTC  CROP  X01 X01_c01.jpg scan_box=530,110,604,158 size=700x454 on=G01
2026-12-02 09:09:24 UTC  CROP  X02 X02_c01.jpg scan_box=655,162,716,215 size=700x608 on=G01
2026-12-02 09:09:24 UTC  CROP  X03 X03_c01.jpg scan_box=584,2090,832,2148 size=700x164 on=G09
2026-12-02 09:10:34 UTC  APPLY  places=16 changed=14 page_sha256=e43369f181265ce34531fbd1da11fad3c413e8ebd01d40a15ce9f433a7101cb9 answers_sha256=74b1cdbd29096407380fed3ae001e2adc91b83678514027be343638abda60f04 unknown_commands=0
2026-12-02 09:10:34 UTC  DONE  all conditions hold
2026-12-02 09:19:15 UTC  APPLY  places=16 changed=14 page_sha256=e43369f181265ce34531fbd1da11fad3c413e8ebd01d40a15ce9f433a7101cb9 answers_sha256=e6df292aefdd2ae44909dae4539a5d82059efffb7b2a7011c043d4b1bbf07519 unknown_commands=0
2026-12-02 09:19:16 UTC  DONE  all conditions hold
2026-12-02 09:19:41 UTC  DONE  all conditions hold
```
