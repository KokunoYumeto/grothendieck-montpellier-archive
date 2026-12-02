# How the run worked: P83_02_83_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P83_02_83_014

Page: cote 83, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 08:14:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:41 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=16
2026-12-01 18:44:21 UTC  CROP  P02 P02_c01.jpg scan_box=213,119,283,176 size=700x570
2026-12-01 18:44:22 UTC  CROP  P05 P05_c01.jpg scan_box=361,115,446,177 size=700x511
2026-12-01 18:44:23 UTC  CROP  P07 P07_c01.jpg scan_box=810,113,1066,302 size=700x517
2026-12-01 18:44:24 UTC  CROP  P08 P08_c01.jpg scan_box=173,344,270,469 size=543x700
2026-12-01 18:44:25 UTC  CROP  P08 P08_c02.jpg scan_box=1003,344,1245,509 size=700x477
2026-12-01 18:44:25 UTC  CROP  P09 P09_c01.jpg scan_box=196,476,422,573 size=700x300
2026-12-01 18:44:26 UTC  CROP  P09 P09_c02.jpg scan_box=493,554,631,674 size=700x609
2026-12-01 18:44:26 UTC  CROP  P09 P09_c03.jpg scan_box=625,550,1102,719 size=700x248
2026-12-01 18:44:26 UTC  CROP  P10 P10_c01.jpg scan_box=223,742,429,907 size=700x561
2026-12-01 18:44:27 UTC  CROP  P11 P11_c01.jpg scan_box=159,993,490,1120 size=700x269
2026-12-01 18:44:27 UTC  CROP  P12 P12_c01.jpg scan_box=1426,1160,1671,1247 size=700x249
2026-12-01 18:44:28 UTC  CROP  P13 P13_c01.jpg scan_box=272,1341,569,1473 size=700x311
2026-12-01 18:44:28 UTC  CROP  P13 P13_c02.jpg scan_box=593,1344,1006,1521 size=700x300
2026-12-01 18:44:29 UTC  CROP  P14 P14_c01.jpg scan_box=1391,1386,1550,1473 size=700x383
2026-12-01 18:44:29 UTC  CROP  P15 P15_c01.jpg scan_box=1458,1589,1573,1657 size=700x414
2026-12-01 18:44:29 UTC  CROP  P16 P16_c01.jpg scan_box=1544,1625,1667,1714 size=700x507
2026-12-01 18:44:29 UTC  CROP  P17 P17_c01.jpg scan_box=1289,1714,1401,1794 size=700x500
2026-12-01 18:44:30 UTC  CROP  P18 P18_c01.jpg scan_box=1543,1718,1664,1798 size=700x463
2026-12-01 18:44:30 UTC  CROP  P20 P20_c01.jpg scan_box=144,1867,654,2032 size=700x226 on=page.jpg
2026-12-01 18:44:30 UTC  CROP  P20 P20_c02.jpg scan_box=1023,1871,1321,2012 size=700x331 on=page.jpg
2026-12-01 18:44:30 UTC  CROP  P21 P21_c01.jpg scan_box=743,2175,1076,2306 size=700x275
2026-12-01 18:44:31 UTC  CROP  P22 P22_c01.jpg scan_box=1380,2173,1614,2288 size=700x344
2026-12-02 08:10:40 UTC  READINGS  places=18 letters=36 seen_sha256=ed0639ec36bbb29a25eb28c27382a5e42dc0907521e762d74e518e69131ac6ef
2026-12-02 08:12:03 UTC  CROP  P08 P08_c03.jpg scan_box=292,334,368,424 size=591x700
2026-12-02 08:12:03 UTC  CROP  P13 P13_c03.jpg scan_box=627,1514,988,1663 size=700x289
2026-12-02 08:14:06 UTC  APPLY  places=18 changed=4 page_sha256=c57ecd57fd5822d8542ecb3469731adf4472754bd805379bbc67169e8dc71dd3 answers_sha256=7ab1c6a2c848b52cfed3b6b889340d5b241dc36adbbea68b05aad8cb482a4fc6 unknown_commands=0
2026-12-02 08:14:06 UTC  DONE  all conditions hold
```
