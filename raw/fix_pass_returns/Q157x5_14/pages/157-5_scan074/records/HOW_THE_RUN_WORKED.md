# How the run worked: Q157x5_14_157-5_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_14_157-5_074

Page: cote 157-5, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:45:12 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=23
2026-12-03 20:45:25 UTC  CROP  P02 P02_c01.jpg scan_box=556,192,1120,287 size=700x118
2026-12-03 20:45:25 UTC  CROP  P09 P09_c01.jpg scan_box=708,743,894,845 size=700x384
2026-12-03 20:45:25 UTC  CROP  P13 P13_c01.jpg scan_box=539,1084,650,1208 size=627x700
2026-12-03 20:45:25 UTC  CROP  P19 P19_c01.jpg scan_box=353,1659,1063,1833 size=700x172
2026-12-03 20:45:25 UTC  CROP  P19 P19_c02.jpg scan_box=374,1816,690,1926 size=700x244
2026-12-03 20:45:25 UTC  CROP  P19 P19_c03.jpg scan_box=721,1751,1057,1896 size=700x302
2026-12-03 20:45:25 UTC  CROP  P19 P19_c04.jpg scan_box=1100,1751,1655,1896 size=700x183
2026-12-03 20:45:25 UTC  CROP  P20 P20_c01.jpg scan_box=243,1986,572,2133 size=700x313
2026-12-03 20:45:25 UTC  CROP  P20 P20_c02.jpg scan_box=583,1956,868,2071 size=700x282
2026-12-03 20:45:25 UTC  CROP  P21 P21_c01.jpg scan_box=1000,1918,1349,2048 size=700x261
2026-12-03 20:45:26 UTC  CROP  P24 P24_c01.jpg scan_box=170,1337,734,1623 size=700x355 on=G03
2026-12-03 20:45:36 UTC  CROP  P21 P21_c02.jpg scan_box=1339,1897,1576,2023 size=700x372
2026-12-03 20:45:52 UTC  READINGS  places=7 letters=7 seen_sha256=cfb94935d98ea74218f2ecb80826f593e194709e2c1ad2eebc29a63b28bdad6f
2026-12-03 20:45:59 UTC  CROP  P05 P05_c01.jpg scan_box=1228,535,1417,606 size=700x263
2026-12-03 20:45:59 UTC  CROP  P10 P10_c01.jpg scan_box=1377,708,1647,778 size=700x181
2026-12-03 20:45:59 UTC  CROP  P12 P12_c01.jpg scan_box=681,949,944,1054 size=700x279
2026-12-03 20:45:59 UTC  CROP  P22 P22_c01.jpg scan_box=847,2017,1119,2110 size=700x239
2026-12-03 20:46:05 UTC  CROP  X01 X01_c01.jpg scan_box=1216,530,1424,608 size=700x262 on=G02
2026-12-03 20:46:05 UTC  CROP  X02 X02_c01.jpg scan_box=1393,703,1657,782 size=700x209 on=G02
2026-12-03 20:46:05 UTC  CROP  X03 X03_c01.jpg scan_box=594,942,957,1061 size=700x229 on=G02
2026-12-03 20:46:05 UTC  CROP  X04 X04_c01.jpg scan_box=835,2017,1129,2118 size=700x240 on=G04
2026-12-03 20:47:00 UTC  APPLY  places=7 changed=11 page_sha256=a21286e7ac034353613289c5ed7beec83db40d8f8f7b92487d0e07d62b5ca0e6 answers_sha256=f3af2123f676541bc73e9a7cd1c92fd709cefc355710ba20a764af252605d47b unknown_commands=0
2026-12-03 20:47:00 UTC  DONE  all conditions hold
2026-12-03 20:47:10 UTC  DONE  all conditions hold
```
