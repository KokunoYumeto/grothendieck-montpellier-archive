# How the run worked: Q156x9_15_156-9_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_15_156-9_073

Page: cote 156-9, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 12:01:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:52:35 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=25
2026-12-03 11:53:47 UTC  CROP  P01 P01_c01.jpg scan_box=515,243,639,359 size=700x655
2026-12-03 11:53:47 UTC  CROP  P01 P01_c02.jpg scan_box=793,248,1031,355 size=700x315
2026-12-03 11:53:48 UTC  CROP  P02 P02_c01.jpg scan_box=410,447,684,520 size=700x186
2026-12-03 11:53:48 UTC  CROP  P04 P04_c01.jpg scan_box=250,507,598,566 size=700x119
2026-12-03 11:53:48 UTC  CROP  P05 P05_c01.jpg scan_box=783,503,1140,577 size=700x145
2026-12-03 11:53:48 UTC  CROP  P06 P06_c01.jpg scan_box=706,587,851,675 size=700x425
2026-12-03 11:53:48 UTC  CROP  P06 P06_c02.jpg scan_box=905,570,1105,670 size=700x350
2026-12-03 11:53:48 UTC  CROP  P08 P08_c01.jpg scan_box=215,806,351,914 size=700x556
2026-12-03 11:53:48 UTC  CROP  P09 P09_c01.jpg scan_box=936,768,1028,855 size=700x662
2026-12-03 11:53:49 UTC  CROP  P10 P10_c01.jpg scan_box=1160,747,1296,860 size=700x582
2026-12-03 11:53:49 UTC  CROP  P10 P10_c02.jpg scan_box=1420,746,1581,851 size=700x457
2026-12-03 11:53:49 UTC  CROP  P11 P11_c01.jpg scan_box=198,961,307,1034 size=700x469
2026-12-03 11:53:49 UTC  CROP  P11 P11_c02.jpg scan_box=690,901,823,1004 size=700x542
2026-12-03 11:53:49 UTC  CROP  P12 P12_c01.jpg scan_box=924,1008,1315,1147 size=700x249
2026-12-03 11:53:49 UTC  CROP  P13 P13_c01.jpg scan_box=816,1154,1181,1234 size=700x153
2026-12-03 11:53:50 UTC  CROP  P14 P14_c01.jpg scan_box=183,1370,313,1434 size=700x345
2026-12-03 11:53:50 UTC  CROP  P14 P14_c02.jpg scan_box=634,1286,811,1405 size=700x471
2026-12-03 11:53:50 UTC  CROP  P16 P16_c01.jpg scan_box=660,1550,1003,1636 size=700x176
2026-12-03 11:53:50 UTC  CROP  P18 P18_c01.jpg scan_box=1099,1619,1334,1697 size=700x232
2026-12-03 11:53:50 UTC  CROP  P19 P19_c01.jpg scan_box=853,1724,1229,1839 size=700x214
2026-12-03 11:53:50 UTC  CROP  P20 P20_c01.jpg scan_box=127,1920,379,2128 size=700x578 on=page.jpg
2026-12-03 11:53:51 UTC  CROP  P21 P21_c01.jpg scan_box=1387,1811,1605,1896 size=700x273
2026-12-03 11:53:51 UTC  CROP  P23 P23_c01.jpg scan_box=640,2123,814,2208 size=700x342
2026-12-03 11:53:51 UTC  CROP  P23 P23_c02.jpg scan_box=1130,2085,1292,2175 size=700x389
2026-12-03 11:53:51 UTC  CROP  P24 P24_c01.jpg scan_box=239,2200,862,2277 size=700x87
2026-12-03 11:53:51 UTC  CROP  P26 P26_c01.jpg scan_box=1132,285,1636,434 size=700x207 on=G01
2026-12-03 11:53:51 UTC  CROP  P27 P27_c01.jpg scan_box=19,821,250,1153 size=487x700 on=G02
2026-12-03 11:53:52 UTC  CROP  P28 P28_c01.jpg scan_box=3,1653,623,2307 size=664x700 on=page.jpg
2026-12-03 11:54:46 UTC  CROP  P19 P19_c02.jpg scan_box=609,1747,809,1857 size=700x385
2026-12-03 11:54:46 UTC  CROP  P20 P20_c02.jpg scan_box=306,1855,722,1980 size=700x210 on=G03
2026-12-03 11:54:46 UTC  CROP  P28 P28_c02.jpg scan_box=31,2016,262,2209 size=700x585 on=M01
2026-12-03 11:56:00 UTC  READINGS  places=22 letters=41 seen_sha256=29ece4cf04c0d1b7fd3fabffec923c50f1992d1d0340f4464093ce3efbc200dd
2026-12-03 12:01:43 UTC  APPLY  places=22 changed=12 page_sha256=554ef01b597223a269424370119c8f0c6e7b4c34fa84f6d3caeb9e914d39a99a answers_sha256=5141811c8c13362cdb5db6199429b79b7bbb5a8c4f6cca18fb98e7fccfb2e5b7 unknown_commands=0
2026-12-03 12:01:43 UTC  DONE  all conditions hold
```
