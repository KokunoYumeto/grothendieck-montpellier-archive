# How the run worked: Q118_03_118_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_03_118_032

Page: cote 118, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:09 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=18
2026-12-02 11:36:39 UTC  CROP  P02 P02_c01.jpg scan_box=533,480,785,590 size=700x306
2026-12-02 11:36:39 UTC  CROP  P03 P03_c01.jpg scan_box=271,471,473,599 size=700x444
2026-12-02 11:36:40 UTC  CROP  P05 P05_c01.jpg scan_box=1021,840,1570,937 size=700x124
2026-12-02 11:36:40 UTC  CROP  P06 P06_c01.jpg scan_box=532,1135,700,1244 size=700x454
2026-12-02 11:36:40 UTC  CROP  P06 P06_c02.jpg scan_box=1170,1114,1361,1231 size=700x429
2026-12-02 11:36:40 UTC  CROP  P07 P07_c01.jpg scan_box=985,1176,1154,1308 size=700x547
2026-12-02 11:36:40 UTC  CROP  P09 P09_c01.jpg scan_box=985,1313,1095,1419 size=700x675
2026-12-02 11:36:40 UTC  CROP  P10 P10_c01.jpg scan_box=1449,1315,1556,1397 size=700x536
2026-12-02 11:36:41 UTC  CROP  P11 P11_c01.jpg scan_box=1296,1459,1405,1542 size=700x533
2026-12-02 11:36:41 UTC  CROP  P12 P12_c01.jpg scan_box=1423,1464,1555,1546 size=700x435
2026-12-02 11:36:41 UTC  CROP  P13 P13_c01.jpg scan_box=608,1701,1025,1818 size=700x196
2026-12-02 11:36:41 UTC  CROP  P14 P14_c01.jpg scan_box=1288,1684,1534,1810 size=700x359
2026-12-02 11:36:42 UTC  CROP  P15 P15_c01.jpg scan_box=275,1843,781,1954 size=700x154
2026-12-02 11:36:42 UTC  CROP  P19 P19_c01.jpg scan_box=1134,604,1691,770 size=700x209 on=G01
2026-12-02 11:36:42 UTC  CROP  P20 P20_c01.jpg scan_box=23,760,391,1454 size=371x700
2026-12-02 11:36:42 UTC  CROP  P20 P20_c02.jpg scan_box=40,800,365,1127 size=696x700 on=G02
2026-12-02 11:37:29 UTC  CROP  P02 P02_c02.jpg scan_box=734,356,1315,469 size=700x136
2026-12-02 11:37:29 UTC  CROP  P06 P06_c03.jpg scan_box=683,1088,917,1224 size=700x407
2026-12-02 11:38:13 UTC  READINGS  places=14 letters=28 seen_sha256=7b454e5fa563d2e4975abfe79ec162fb857d6b54c24d7612b18ece7bab26d440
2026-12-02 11:40:00 UTC  APPLY  places=14 changed=6 page_sha256=7f76df280eff4a66192fcee97227882634c82d5463f74d3316549bcd8db24d34 answers_sha256=d0a782cda3bc7325adf1964f536012c7c1b0140bf5e16e4ca138fdd4c6beb7fe unknown_commands=0
2026-12-02 11:40:01 UTC  DONE  all conditions hold
2026-12-02 12:01:40 UTC  DONE  all conditions hold
```
