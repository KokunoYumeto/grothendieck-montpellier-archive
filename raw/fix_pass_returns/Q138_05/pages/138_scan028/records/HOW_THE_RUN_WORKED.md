# How the run worked: Q138_05_138_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_05_138_028

Page: cote 138, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:38 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-02 12:55:57 UTC  CROP  P01 P01_c01.jpg scan_box=442,43,559,130 size=700x521
2026-12-02 12:55:58 UTC  CROP  P03 P03_c01.jpg scan_box=677,150,787,242 size=700x585
2026-12-02 12:55:58 UTC  CROP  P06 P06_c01.jpg scan_box=628,350,799,440 size=700x368
2026-12-02 12:55:58 UTC  CROP  P06 P06_c02.jpg scan_box=792,357,1068,463 size=700x269
2026-12-02 12:55:58 UTC  CROP  P07 P07_c01.jpg scan_box=559,588,691,695 size=700x567
2026-12-02 12:55:59 UTC  CROP  P08 P08_c01.jpg scan_box=562,720,926,824 size=700x200
2026-12-02 12:55:59 UTC  CROP  P08 P08_c02.jpg scan_box=988,715,1334,920 size=700x415
2026-12-02 12:55:59 UTC  CROP  P08 P08_c03.jpg scan_box=772,967,1452,1091 size=700x128
2026-12-02 12:55:59 UTC  CROP  P09 P09_c01.jpg scan_box=398,1118,546,1216 size=700x464
2026-12-02 12:56:00 UTC  CROP  P10 P10_c01.jpg scan_box=1258,1130,1375,1212 size=700x491
2026-12-02 12:56:00 UTC  CROP  P11 P11_c01.jpg scan_box=1368,1159,1464,1221 size=700x452
2026-12-02 12:56:00 UTC  CROP  P12 P12_c01.jpg scan_box=1469,1117,1586,1222 size=700x628
2026-12-02 12:56:01 UTC  CROP  P13 P13_c01.jpg scan_box=616,1325,975,1432 size=700x209
2026-12-02 12:56:01 UTC  CROP  P14 P14_c01.jpg scan_box=937,1612,1201,1866 size=700x673
2026-12-02 12:56:01 UTC  CROP  P14 P14_c02.jpg scan_box=1090,1518,1258,1638 size=700x500
2026-12-02 12:56:02 UTC  CROP  P14 P14_c03.jpg scan_box=1243,1618,1601,1868 size=700x489
2026-12-02 12:56:02 UTC  CROP  P16 P16_c01.jpg scan_box=527,2040,872,2258 size=700x442
2026-12-02 12:56:02 UTC  CROP  P16 P16_c02.jpg scan_box=994,2044,1160,2185 size=700x595
2026-12-02 12:56:03 UTC  CROP  P16 P16_c03.jpg scan_box=1002,2175,1431,2260 size=700x139
2026-12-02 12:57:26 UTC  CROP  P15 P15_c01.jpg scan_box=719,1929,1076,2013 size=700x165
2026-12-02 12:58:14 UTC  READINGS  places=13 letters=22 seen_sha256=ff88053fa86b1cfae155ff37e5f94ebf3ba2f4b66fc245e62f2dd8362a7c0ab7
2026-12-02 13:00:26 UTC  APPLY  places=13 changed=8 page_sha256=fc27c5c48a4e02b2551a0f01e265a295afb7c99ee172a279cdf2627528e8c02a answers_sha256=dbbb7cc8837d8e04ed5034aea8d1658e0c19dcf68079b7374c6ff152db261edd unknown_commands=0
2026-12-02 13:00:26 UTC  DONE  all conditions hold
2026-12-02 13:17:05 UTC  DONE  all conditions hold
2026-12-02 13:18:49 UTC  DONE  all conditions hold
```
