# How the run worked: Q64_01_64_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_01_64_120

Page: cote 64, scan 120. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:11 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=20
2026-12-02 12:46:49 UTC  CROP  P01 P01_c01.jpg scan_box=966,47,1384,143 size=700x161
2026-12-02 12:46:51 UTC  CROP  P03 P03_c01.jpg scan_box=554,194,713,313 size=700x524
2026-12-02 12:46:52 UTC  CROP  P03 P03_c02.jpg scan_box=767,195,1111,306 size=700x226
2026-12-02 12:46:53 UTC  CROP  P03 P03_c03.jpg scan_box=1124,203,1607,309 size=700x154
2026-12-02 12:46:54 UTC  CROP  P04 P04_c01.jpg scan_box=324,309,649,451 size=700x306
2026-12-02 12:46:54 UTC  CROP  P05 P05_c01.jpg scan_box=625,310,1169,442 size=700x170
2026-12-02 12:46:55 UTC  CROP  P06 P06_c01.jpg scan_box=489,436,861,564 size=700x241
2026-12-02 12:46:55 UTC  CROP  P06 P06_c02.jpg scan_box=933,422,1218,525 size=700x253
2026-12-02 12:46:56 UTC  CROP  P09 P09_c01.jpg scan_box=585,713,913,843 size=700x277
2026-12-02 12:46:56 UTC  CROP  P09 P09_c02.jpg scan_box=904,680,1146,816 size=700x393
2026-12-02 12:46:57 UTC  CROP  P09 P09_c03.jpg scan_box=1161,660,1614,823 size=700x252
2026-12-02 12:46:57 UTC  CROP  P10 P10_c01.jpg scan_box=241,975,314,1060 size=601x700
2026-12-02 12:46:57 UTC  CROP  P11 P11_c01.jpg scan_box=591,1003,953,1130 size=700x246
2026-12-02 12:46:58 UTC  CROP  P13 P13_c01.jpg scan_box=995,1199,1399,1308 size=700x189
2026-12-02 12:46:58 UTC  CROP  P13 P13_c02.jpg scan_box=759,1397,1100,1505 size=700x222
2026-12-02 12:46:58 UTC  CROP  P13 P13_c03.jpg scan_box=987,1432,1502,1521 size=700x121
2026-12-02 12:46:59 UTC  CROP  P13 P13_c04.jpg scan_box=571,1604,835,1702 size=700x260
2026-12-02 12:46:59 UTC  CROP  P17 P17_c01.jpg scan_box=626,1906,944,2030 size=700x273
2026-12-02 12:46:59 UTC  CROP  P17 P17_c02.jpg scan_box=1237,1884,1659,2011 size=700x211
2026-12-02 12:46:59 UTC  CROP  P19 P19_c01.jpg scan_box=1233,1977,1604,2070 size=700x175
2026-12-02 12:47:00 UTC  CROP  P20 P20_c01.jpg scan_box=641,2179,1141,2297 size=700x165
2026-12-02 12:48:20 UTC  READINGS  places=15 letters=30 seen_sha256=ff069647df8e3ff04e2c126c2ccafe29ae54e380fb348c24970b6e55ce340368
2026-12-02 12:50:07 UTC  CROP  P13 P13_c05.jpg scan_box=1058,1570,1295,1664 size=700x278
2026-12-02 12:53:19 UTC  APPLY  places=15 changed=6 page_sha256=5555b670f5316d276883674715381fc3be35af00b28911b8aa54a79c9eb8236a answers_sha256=bc8e33cfe6854cd4bcb38654b3877103f4ff22e08a95fabf68be6e6216f9f9f8 unknown_commands=0
2026-12-02 12:53:19 UTC  DONE  all conditions hold
2026-12-02 13:23:29 UTC  DONE  all conditions hold
```
