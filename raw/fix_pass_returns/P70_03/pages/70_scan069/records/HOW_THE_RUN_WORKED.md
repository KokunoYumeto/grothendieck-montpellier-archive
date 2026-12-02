# How the run worked: P70_03_70_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_03_70_069

Page: cote 70, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:06:36 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=15
2026-12-02 08:08:51 UTC  CROP  P02 P02_c01.jpg scan_box=674,231,783,292 size=700x392
2026-12-02 08:08:51 UTC  CROP  P03 P03_c01.jpg scan_box=1438,219,1529,301 size=700x631
2026-12-02 08:08:51 UTC  CROP  P04 P04_c01.jpg scan_box=1345,526,1423,591 size=700x583
2026-12-02 08:08:51 UTC  CROP  P05 P05_c01.jpg scan_box=774,939,985,1035 size=700x318
2026-12-02 08:08:51 UTC  CROP  P05 P05_c02.jpg scan_box=258,946,396,1032 size=700x436
2026-12-02 08:08:51 UTC  CROP  P06 P06_c01.jpg scan_box=1191,1052,1325,1121 size=700x360
2026-12-02 08:08:52 UTC  CROP  P07 P07_c01.jpg scan_box=277,1078,359,1128 size=700x427
2026-12-02 08:08:52 UTC  CROP  P09 P09_c01.jpg scan_box=385,1711,693,1781 size=700x159
2026-12-02 08:08:52 UTC  CROP  P10 P10_c01.jpg scan_box=1098,1693,1267,1820 size=700x526
2026-12-02 08:08:52 UTC  CROP  P11 P11_c01.jpg scan_box=821,1809,1225,1920 size=700x192
2026-12-02 08:08:52 UTC  CROP  P12 P12_c01.jpg scan_box=254,1938,522,2037 size=700x259
2026-12-02 08:08:52 UTC  CROP  P14 P14_c01.jpg scan_box=505,2015,962,2163 size=700x227
2026-12-02 08:08:53 UTC  CROP  P16 P16_c01.jpg scan_box=1325,871,1657,1071 size=700x422
2026-12-02 08:08:53 UTC  CROP  P17 P17_c01.jpg scan_box=1321,1035,1585,1191 size=700x414
2026-12-02 08:08:53 UTC  CROP  P18 P18_c01.jpg scan_box=19,1171,283,1667 size=373x700
2026-12-02 08:08:53 UTC  CROP  P19 P19_c01.jpg scan_box=175,1242,699,1495 size=700x338
2026-12-02 08:08:53 UTC  CROP  P20 P20_c01.jpg scan_box=714,1258,1278,1591 size=700x413
2026-12-02 08:08:53 UTC  CROP  P21 P21_c01.jpg scan_box=1281,1574,1677,1862 size=700x509
2026-12-02 08:08:54 UTC  CROP  P22 P22_c01.jpg scan_box=62,2055,311,2181 size=700x354 on=G06
2026-12-02 08:08:54 UTC  CROP  P23 P23_c01.jpg scan_box=38,2222,244,2323 size=700x343 on=G06
2026-12-02 08:10:35 UTC  CROP  P11 P11_c02.jpg scan_box=1189,1811,1568,1927 size=700x214
2026-12-02 08:12:24 UTC  READINGS  places=19 letters=36 seen_sha256=e74fc859da05d503f95547ecc26a40145e74983b56fb3ce7794e2685f63c15a2
2026-12-02 08:15:11 UTC  CROP  P14 P14_c02.jpg scan_box=1395,1938,1558,2007 size=700x296
2026-12-02 08:19:40 UTC  APPLY  places=19 changed=16 page_sha256=9f816c27e8848244219c1127bdd1b90707fc2105f73606d5854736077ddf74a8 answers_sha256=415c9132f8872fb65b45f586ffef614dbff16e80075e73d878ca2dac8be5f670 unknown_commands=0
2026-12-02 08:19:40 UTC  DONE-NOT-YET  2 missing
2026-12-02 08:21:51 UTC  CROP  P01 P01_c01.jpg scan_box=731,83,1082,211 size=700x255
2026-12-02 08:21:52 UTC  CROP  X02 X02_c01.jpg scan_box=621,1721,684,1776 size=700x611 on=G05
2026-12-02 08:23:09 UTC  APPLY  places=19 changed=16 page_sha256=9f816c27e8848244219c1127bdd1b90707fc2105f73606d5854736077ddf74a8 answers_sha256=bb9beb2651da793b695cfd91008f21061eef5935b94f39c0b9eff2a8e035353d unknown_commands=0
2026-12-02 08:23:09 UTC  DONE  all conditions hold
2026-12-02 08:28:55 UTC  DONE  all conditions hold
```
