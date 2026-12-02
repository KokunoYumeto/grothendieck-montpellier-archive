# How the run worked: Q69_04_69_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_04_69_058

Page: cote 69, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:09:50 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=21
2026-12-02 12:10:46 UTC  CROP  P01 P01_c01.jpg scan_box=418,45,686,128 size=700x217
2026-12-02 12:10:47 UTC  CROP  P02 P02_c01.jpg scan_box=635,137,835,224 size=700x304
2026-12-02 12:10:47 UTC  CROP  P03 P03_c01.jpg scan_box=501,267,662,344 size=700x335
2026-12-02 12:10:47 UTC  CROP  P05 P05_c01.jpg scan_box=832,452,909,520 size=700x618
2026-12-02 12:10:47 UTC  CROP  P07 P07_c01.jpg scan_box=502,565,627,627 size=700x347
2026-12-02 12:10:47 UTC  CROP  P08 P08_c01.jpg scan_box=1257,554,1412,643 size=700x402
2026-12-02 12:10:48 UTC  CROP  P09 P09_c01.jpg scan_box=552,662,628,736 size=700x682
2026-12-02 12:10:48 UTC  CROP  P11 P11_c01.jpg scan_box=324,732,796,851 size=700x176
2026-12-02 12:10:48 UTC  CROP  P15 P15_c01.jpg scan_box=842,1024,1068,1153 size=700x400
2026-12-02 12:10:48 UTC  CROP  P16 P16_c01.jpg scan_box=313,1185,369,1255 size=560x700
2026-12-02 12:10:48 UTC  CROP  P17 P17_c01.jpg scan_box=694,1161,784,1249 size=700x684
2026-12-02 12:10:49 UTC  CROP  P18 P18_c01.jpg scan_box=327,1257,675,1365 size=700x217
2026-12-02 12:10:49 UTC  CROP  P19 P19_c01.jpg scan_box=1195,1335,1469,1425 size=700x230
2026-12-02 12:10:49 UTC  CROP  P21 P21_c01.jpg scan_box=1004,1838,1380,1915 size=700x143
2026-12-02 12:11:24 UTC  CROP  P09 P09_c02.jpg scan_box=632,658,718,739 size=700x659
2026-12-02 12:11:24 UTC  CROP  P21 P21_c02.jpg scan_box=63,2040,287,2204 size=700x512 on=page.jpg
2026-12-02 12:11:24 UTC  CROP  P19 P19_c02.jpg scan_box=298,1433,917,1650 size=700x245 on=page.jpg
2026-12-02 12:11:24 UTC  CROP  P19 P19_c03.jpg scan_box=894,1433,1480,1650 size=700x259 on=page.jpg
2026-12-02 12:12:03 UTC  READINGS  places=15 letters=30 seen_sha256=16dfe3aef02cc54bcf808838b2d0c16b3c46e61d17ccd7af290fd57f77152ce3
2026-12-02 12:13:29 UTC  CROP  X01 X01_c01.jpg scan_box=701,1271,898,1338 size=700x238 on=G03
2026-12-02 12:14:20 UTC  APPLY  places=15 changed=3 page_sha256=1a638ca29f378d9c0eb46f54644a1001b6cd44687c94b1e42a1ed347b3534a39 answers_sha256=532aaed0d2f1632ad73370a62b9e6c8d6b7beb76f623fa0a5bc0027bc29219d9 unknown_commands=0
2026-12-02 12:14:20 UTC  DONE  all conditions hold
2026-12-02 12:44:36 UTC  DONE  all conditions hold
```
