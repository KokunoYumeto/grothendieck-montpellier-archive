# How the run worked: Q127_03_127_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_03_127_015

Page: cote 127, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:39 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-02 12:21:00 UTC  CROP  P01 P01_c01.jpg scan_box=348,16,532,78 size=700x236
2026-12-02 12:21:00 UTC  CROP  P02 P02_c01.jpg scan_box=601,18,824,151 size=700x417
2026-12-02 12:21:01 UTC  CROP  P03 P03_c01.jpg scan_box=564,154,771,226 size=700x243
2026-12-02 12:21:01 UTC  CROP  P03 P03_c02.jpg scan_box=701,218,867,333 size=700x485
2026-12-02 12:21:01 UTC  CROP  P04 P04_c01.jpg scan_box=1253,226,1543,336 size=700x266
2026-12-02 12:21:01 UTC  CROP  P05 P05_c01.jpg scan_box=1045,338,1261,514 size=700x570
2026-12-02 12:21:01 UTC  CROP  P05 P05_c02.jpg scan_box=1369,343,1666,589 size=700x580
2026-12-02 12:21:01 UTC  CROP  P06 P06_c01.jpg scan_box=1036,570,1132,688 size=569x700
2026-12-02 12:21:02 UTC  CROP  P07 P07_c01.jpg scan_box=1393,588,1666,670 size=700x210
2026-12-02 12:21:02 UTC  CROP  P08 P08_c01.jpg scan_box=337,539,595,733 size=700x526
2026-12-02 12:21:02 UTC  CROP  P09 P09_c01.jpg scan_box=202,761,453,964 size=700x566
2026-12-02 12:21:02 UTC  CROP  P09 P09_c02.jpg scan_box=773,680,999,920 size=659x700
2026-12-02 12:21:02 UTC  CROP  P10 P10_c01.jpg scan_box=1037,678,1371,785 size=700x224
2026-12-02 12:21:02 UTC  CROP  P10 P10_c02.jpg scan_box=1150,869,1538,1019 size=700x271
2026-12-02 12:21:03 UTC  CROP  P11 P11_c01.jpg scan_box=236,1242,427,1468 size=592x700
2026-12-02 12:21:03 UTC  CROP  P12 P12_c01.jpg scan_box=554,1078,970,1381 size=700x510
2026-12-02 12:21:03 UTC  CROP  P12 P12_c02.jpg scan_box=986,1204,1298,1382 size=700x399
2026-12-02 12:21:03 UTC  CROP  P13 P13_c01.jpg scan_box=736,1498,971,1598 size=700x298
2026-12-02 12:21:03 UTC  CROP  P14 P14_c01.jpg scan_box=1067,1485,1267,1586 size=700x354
2026-12-02 12:21:04 UTC  CROP  P14 P14_c02.jpg scan_box=1067,1608,1639,1722 size=700x140
2026-12-02 12:22:22 UTC  CROP  P05 P05_c03.jpg scan_box=1366,473,1666,593 size=700x280
2026-12-02 12:22:22 UTC  CROP  P12 P12_c03.jpg scan_box=546,1295,688,1385 size=700x444
2026-12-02 12:22:22 UTC  CROP  P14 P14_c03.jpg scan_box=1565,1595,1651,1720 size=482x700
2026-12-02 12:23:16 UTC  READINGS  places=14 letters=28 seen_sha256=ae2ffd3d30724719c49d9e2c800817c6f3506388b564bef248eff62ac54d8cd9
2026-12-02 12:26:31 UTC  APPLY  places=14 changed=7 page_sha256=69f5a405bf3ed93b00bf42ab432e1f4e8ed685a2113c0c7ac5d73e60226b997d answers_sha256=5f7ce2fac4bb2824211b1df782d917e969bfa2962cb8b1cddb05f05822ea322b unknown_commands=0
2026-12-02 12:26:31 UTC  DONE  all conditions hold
2026-12-02 12:48:07 UTC  DONE  all conditions hold
```
