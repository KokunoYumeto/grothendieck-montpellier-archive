# How the run worked: P70_12_70_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_12_70_117

Page: cote 70, scan 117. Written by tools/done.py from out/progress.log, 2026-12-01 18:42:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:31:02 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=21
2026-12-01 18:31:58 UTC  CROP  P01 P01_c01.jpg scan_box=423,57,565,167 size=700x542
2026-12-01 18:31:58 UTC  CROP  P02 P02_c01.jpg scan_box=1498,94,1599,165 size=700x492
2026-12-01 18:31:59 UTC  CROP  P03 P03_c01.jpg scan_box=469,163,676,255 size=700x311
2026-12-01 18:31:59 UTC  CROP  P04 P04_c01.jpg scan_box=560,391,733,455 size=700x259
2026-12-01 18:31:59 UTC  CROP  P05 P05_c01.jpg scan_box=902,372,1141,464 size=700x269
2026-12-01 18:32:00 UTC  CROP  P06 P06_c01.jpg scan_box=1000,481,1251,568 size=700x243
2026-12-01 18:32:00 UTC  CROP  P07 P07_c01.jpg scan_box=1307,466,1585,557 size=700x229
2026-12-01 18:32:00 UTC  CROP  P08 P08_c01.jpg scan_box=1441,546,1614,616 size=700x283
2026-12-01 18:32:01 UTC  CROP  P09 P09_c01.jpg scan_box=1305,667,1661,774 size=700x210
2026-12-01 18:32:02 UTC  CROP  P10 P10_c01.jpg scan_box=946,850,1212,968 size=700x311
2026-12-01 18:32:03 UTC  CROP  P11 P11_c01.jpg scan_box=452,1075,956,1159 size=700x117
2026-12-01 18:32:04 UTC  CROP  P11 P11_c02.jpg scan_box=450,1160,952,1244 size=700x117
2026-12-01 18:32:04 UTC  CROP  P11 P11_c03.jpg scan_box=451,1235,981,1336 size=700x133
2026-12-01 18:32:05 UTC  CROP  P13 P13_c01.jpg scan_box=855,1351,1241,1443 size=700x167
2026-12-01 18:32:05 UTC  CROP  P14 P14_c01.jpg scan_box=855,1455,1202,1561 size=700x214
2026-12-01 18:32:06 UTC  CROP  P15 P15_c01.jpg scan_box=777,1661,1226,1760 size=700x154
2026-12-01 18:32:06 UTC  CROP  P16 P16_c01.jpg scan_box=356,1800,663,1909 size=700x249
2026-12-01 18:32:07 UTC  CROP  P17 P17_c01.jpg scan_box=802,1818,1016,1902 size=700x275
2026-12-01 18:32:07 UTC  CROP  P18 P18_c01.jpg scan_box=594,2035,762,2102 size=700x279
2026-12-01 18:32:08 UTC  CROP  P19 P19_c01.jpg scan_box=1285,2009,1410,2086 size=700x431
2026-12-01 18:32:09 UTC  CROP  P20 P20_c01.jpg scan_box=1426,2003,1555,2101 size=700x532
2026-12-01 18:32:10 UTC  CROP  P21 P21_c01.jpg scan_box=477,2088,971,2186 size=700x139
2026-12-01 18:33:34 UTC  READINGS  places=20 letters=40 seen_sha256=58817b307c4a998e736b7185d4b0f97c01d7827310ff2b23c1c2a9568177d984
2026-12-01 18:40:39 UTC  CROP  P05 P05_c02.jpg scan_box=917,415,991,470 size=700x520
2026-12-01 18:40:40 UTC  CROP  P11 P11_c04.jpg scan_box=538,1072,718,1162 size=700x350
2026-12-01 18:40:40 UTC  CROP  P10 P10_c02.jpg scan_box=946,861,1034,930 size=700x549
2026-12-01 18:42:51 UTC  APPLY  places=20 changed=10 page_sha256=a42ef2e88455dd8f4abbd04917a32aa72a152bda7600008192eb98753c0b2a5f answers_sha256=cbe20f9e35f72fb81070abe8e5b15bb8eec632a4780400a791f21b7523ce543a unknown_commands=0
2026-12-01 18:42:52 UTC  DONE  all conditions hold
```
