# How the run worked: Q14_04_14_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_04_14_064

Page: cote 14, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:53 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=22
2026-12-02 12:00:13 UTC  CROP  P01 P01_c01.jpg scan_box=234,90,384,151 size=700x285
2026-12-02 12:00:13 UTC  CROP  P02 P02_c01.jpg scan_box=1222,86,1309,156 size=700x563
2026-12-02 12:00:13 UTC  CROP  P04 P04_c01.jpg scan_box=1189,278,1288,342 size=700x453
2026-12-02 12:00:13 UTC  CROP  P06 P06_c01.jpg scan_box=887,390,1248,471 size=700x157
2026-12-02 12:00:14 UTC  CROP  P08 P08_c01.jpg scan_box=171,632,263,722 size=700x685
2026-12-02 12:00:14 UTC  CROP  P09 P09_c01.jpg scan_box=424,638,711,733 size=700x232
2026-12-02 12:00:14 UTC  CROP  P10 P10_c01.jpg scan_box=754,607,1124,699 size=700x174
2026-12-02 12:00:14 UTC  CROP  P11 P11_c01.jpg scan_box=1327,612,1574,694 size=700x232
2026-12-02 12:00:14 UTC  CROP  P12 P12_c01.jpg scan_box=1153,800,1570,912 size=700x188
2026-12-02 12:00:15 UTC  CROP  P13 P13_c01.jpg scan_box=450,1341,623,1411 size=700x283
2026-12-02 12:00:15 UTC  CROP  P14 P14_c01.jpg scan_box=600,1283,1110,1395 size=700x154
2026-12-02 12:00:15 UTC  CROP  P15 P15_c01.jpg scan_box=217,1541,450,1647 size=700x318
2026-12-02 12:00:15 UTC  CROP  P16 P16_c01.jpg scan_box=1242,1594,1459,1692 size=700x316
2026-12-02 12:00:16 UTC  CROP  P17 P17_c01.jpg scan_box=668,1733,891,1811 size=700x245
2026-12-02 12:00:16 UTC  CROP  P18 P18_c01.jpg scan_box=1426,1700,1579,1773 size=700x334
2026-12-02 12:00:16 UTC  CROP  P19 P19_c01.jpg scan_box=333,1853,725,1923 size=700x125
2026-12-02 12:00:16 UTC  CROP  P20 P20_c01.jpg scan_box=1437,1794,1668,1899 size=700x318
2026-12-02 12:00:17 UTC  CROP  P21 P21_c01.jpg scan_box=691,1929,861,1997 size=700x280
2026-12-02 12:00:17 UTC  CROP  P23 P23_c01.jpg scan_box=360,17,748,95 size=700x141 on=G01
2026-12-02 12:00:17 UTC  CROP  P23 P23_c02.jpg scan_box=728,17,1089,92 size=700x145 on=G01
2026-12-02 12:02:12 UTC  CROP  P11 P11_c02.jpg scan_box=1444,621,1568,695 size=700x418
2026-12-02 12:02:12 UTC  CROP  P23 P23_c03.jpg scan_box=1531,549,1667,625 size=700x391 on=G02
2026-12-02 12:02:42 UTC  READINGS  places=19 letters=38 seen_sha256=6d57a3ed8e6bb84b979e64d3f0f2e63a1aeef29e97166ed2f322b932ee4e1a19
2026-12-02 12:06:09 UTC  APPLY  places=19 changed=8 page_sha256=2d1e88e8af1936334346bf58decd511d73a50e4e65e25e04991d9cb0f9b003c2 answers_sha256=776a135b14a801211fc17bc02abd7ae551e5fe7fee28d7baf2cbff7cd93c74ce unknown_commands=0
2026-12-02 12:06:09 UTC  DONE  all conditions hold
2026-12-02 12:19:08 UTC  DONE  all conditions hold
```
