# How the run worked: Q52_02_52_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_02_52_011

Page: cote 52, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:30:45 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=23
2026-12-02 09:32:01 UTC  CROP  P01 P01_c01.jpg scan_box=848,22,1274,130 size=700x177
2026-12-02 09:32:01 UTC  CROP  P01 P01_c02.jpg scan_box=1128,20,1227,84 size=700x453
2026-12-02 09:32:01 UTC  CROP  P03 P03_c01.jpg scan_box=338,267,862,336 size=700x92
2026-12-02 09:32:02 UTC  CROP  P07 P07_c01.jpg scan_box=548,562,639,654 size=692x700
2026-12-02 09:32:02 UTC  CROP  P08 P08_c01.jpg scan_box=1241,567,1374,664 size=700x511
2026-12-02 09:32:02 UTC  CROP  P09 P09_c01.jpg scan_box=332,695,640,770 size=700x170 on=G02
2026-12-02 09:32:02 UTC  CROP  P10 P10_c01.jpg scan_box=549,1242,731,1359 size=700x450
2026-12-02 09:32:02 UTC  CROP  P12 P12_c01.jpg scan_box=609,1334,736,1423 size=700x491
2026-12-02 09:32:02 UTC  CROP  P13 P13_c01.jpg scan_box=831,1406,1460,1543 size=700x152
2026-12-02 09:32:02 UTC  CROP  P14 P14_c01.jpg scan_box=779,1573,862,1631 size=700x489
2026-12-02 09:32:03 UTC  CROP  P16 P16_c01.jpg scan_box=1231,1539,1357,1604 size=700x361
2026-12-02 09:32:03 UTC  CROP  P19 P19_c01.jpg scan_box=715,1740,820,1812 size=700x480
2026-12-02 09:32:03 UTC  CROP  P20 P20_c01.jpg scan_box=887,1708,1113,1822 size=700x353
2026-12-02 09:32:03 UTC  CROP  P21 P21_c01.jpg scan_box=1060,1824,1319,1901 size=700x208
2026-12-02 09:32:03 UTC  CROP  P22 P22_c01.jpg scan_box=849,1910,939,1983 size=700x568
2026-12-02 09:32:03 UTC  CROP  P23 P23_c01.jpg scan_box=978,1994,1062,2073 size=700x658
2026-12-02 09:33:21 UTC  READINGS  places=15 letters=30 seen_sha256=1f5c253bdbc9940804e82bcd15736ab4daf09d13c5eb7273719e680db9c6ce09
2026-12-02 09:34:58 UTC  CROP  P09 P09_c02.jpg scan_box=332,698,443,764 size=700x416 on=G02
2026-12-02 09:34:59 UTC  CROP  P20 P20_c02.jpg scan_box=895,1716,956,1791 size=569x700
2026-12-02 09:35:24 UTC  CROP  P09 P09_c03.jpg scan_box=419,697,502,764 size=700x565 on=G02
2026-12-02 09:36:45 UTC  APPLY  places=15 changed=6 page_sha256=d180883b3a5cf11d4e9b10ab8d29c8f6ad1fb57fa0621386558c69783883d55e answers_sha256=bcd7e7bfbf37f2cd01be05e6921eff31917dc75426b946dbbf5ed502b1f1aa90 unknown_commands=0
2026-12-02 09:36:45 UTC  DONE  all conditions hold
2026-12-02 09:49:58 UTC  DONE  all conditions hold
```
