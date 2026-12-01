# How the run worked: P79_33_79_286

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_33_79_286

Page: cote 79, scan 286. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:36:03 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=10
2026-12-01 18:38:11 UTC  CROP  P01 P01_c01.jpg scan_box=377,32,778,134 size=700x178
2026-12-01 18:38:12 UTC  CROP  P01 P01_c02.jpg scan_box=240,292,364,381 size=700x502
2026-12-01 18:38:13 UTC  CROP  P02 P02_c01.jpg scan_box=918,39,1295,168 size=700x240
2026-12-01 18:38:14 UTC  CROP  P02 P02_c02.jpg scan_box=894,299,1137,422 size=700x354
2026-12-01 18:38:15 UTC  CROP  P03 P03_c01.jpg scan_box=1444,379,1531,447 size=700x547
2026-12-01 18:38:15 UTC  CROP  P04 P04_c01.jpg scan_box=1438,534,1541,615 size=700x550
2026-12-01 18:38:16 UTC  CROP  P05 P05_c01.jpg scan_box=1362,373,1434,505 size=382x700
2026-12-01 18:38:16 UTC  CROP  P06 P06_c01.jpg scan_box=430,578,759,683 size=700x223
2026-12-01 18:38:17 UTC  CROP  P07 P07_c01.jpg scan_box=1210,572,1439,727 size=700x474
2026-12-01 18:38:18 UTC  CROP  P08 P08_c01.jpg scan_box=801,427,879,546 size=459x700
2026-12-01 18:38:18 UTC  CROP  P09 P09_c01.jpg scan_box=802,562,879,672 size=490x700
2026-12-01 18:38:19 UTC  CROP  P10 P10_c01.jpg scan_box=897,895,977,1075 size=311x700
2026-12-01 18:38:20 UTC  CROP  P11 P11_c01.jpg scan_box=506,724,866,851 size=700x247
2026-12-01 18:38:20 UTC  CROP  P11 P11_c02.jpg scan_box=894,721,1195,809 size=700x205
2026-12-01 18:38:21 UTC  CROP  P12 P12_c01.jpg scan_box=194,913,629,1051 size=700x222
2026-12-01 18:38:21 UTC  CROP  P13 P13_c01.jpg scan_box=978,782,1052,896 size=454x700
2026-12-01 18:38:22 UTC  CROP  P14 P14_c01.jpg scan_box=1261,741,1393,910 size=547x700
2026-12-01 18:38:23 UTC  CROP  P14 P14_c02.jpg scan_box=1407,734,1560,902 size=638x700
2026-12-01 18:38:23 UTC  CROP  P16 P16_c01.jpg scan_box=447,1566,684,1723 size=700x464
2026-12-01 18:38:24 UTC  CROP  P16 P16_c02.jpg scan_box=1229,1565,1525,1740 size=700x414
2026-12-01 18:38:24 UTC  CROP  P17 P17_c01.jpg scan_box=1193,1979,1512,2126 size=700x323
2026-12-01 18:38:25 UTC  CROP  P19 P19_c01.jpg scan_box=849,2231,916,2287 size=700x585
2026-12-01 18:38:25 UTC  CROP  P20 P20_c01.jpg scan_box=436,2227,573,2291 size=700x327
2026-12-01 18:38:25 UTC  CROP  P21 P21_c01.jpg scan_box=1568,253,1652,765 size=115x700 on=G02
2026-12-01 18:40:27 UTC  READINGS  places=19 letters=38 seen_sha256=50ab18ece9f94796cc9df3be2b64be676f836114bd624d7560fffc8c018e98f4
2026-12-01 18:41:22 UTC  CROP  P01 P01_c03.jpg scan_box=574,287,859,468 size=700x445
2026-12-01 18:43:40 UTC  APPLY  places=19 changed=6 page_sha256=0da4c7250a260d8cf4683f76cea49364e068ddd11532c5183606e126ff008e95 answers_sha256=6ae3b8960789305b0bf3f612fac1ebc0f50a35bcdb0c090c44b81e242579d8d7 unknown_commands=0
2026-12-01 18:43:40 UTC  DONE  all conditions hold
```
