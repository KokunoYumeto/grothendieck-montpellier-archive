# How the run worked: Q128_05_128_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_05_128_026

Page: cote 128, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:19 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=24
2026-12-02 11:53:19 UTC  CROP  P01 P01_c01.jpg scan_box=738,48,983,145 size=700x277
2026-12-02 11:53:19 UTC  CROP  P02 P02_c01.jpg scan_box=965,88,1033,145 size=700x587
2026-12-02 11:53:19 UTC  CROP  P06 P06_c01.jpg scan_box=438,211,910,320 size=700x162
2026-12-02 11:53:19 UTC  CROP  P07 P07_c01.jpg scan_box=726,336,1036,401 size=700x147
2026-12-02 11:53:19 UTC  CROP  P08 P08_c01.jpg scan_box=358,413,427,483 size=690x700
2026-12-02 11:53:20 UTC  CROP  P09 P09_c01.jpg scan_box=814,414,1097,481 size=700x166
2026-12-02 11:53:20 UTC  CROP  P10 P10_c01.jpg scan_box=355,497,468,569 size=700x446
2026-12-02 11:53:20 UTC  CROP  P11 P11_c01.jpg scan_box=983,501,1254,571 size=700x181
2026-12-02 11:53:20 UTC  CROP  P15 P15_c01.jpg scan_box=481,808,684,929 size=700x417
2026-12-02 11:53:20 UTC  CROP  P16 P16_c01.jpg scan_box=494,1055,733,1124 size=700x202
2026-12-02 11:53:20 UTC  CROP  P17 P17_c01.jpg scan_box=507,1127,911,1208 size=700x140
2026-12-02 11:53:21 UTC  CROP  P18 P18_c01.jpg scan_box=469,1225,569,1312 size=700x609
2026-12-02 11:53:21 UTC  CROP  P19 P19_c01.jpg scan_box=864,1219,1179,1302 size=700x184
2026-12-02 11:53:21 UTC  CROP  P22 P22_c01.jpg scan_box=649,1851,720,1923 size=690x700
2026-12-02 11:53:21 UTC  CROP  P25 P25_c01.jpg scan_box=7,401,462,913 size=622x700 on=page.jpg
2026-12-02 11:53:21 UTC  CROP  P25 P25_c02.jpg scan_box=3,828,451,1375 size=573x700 on=page.jpg
2026-12-02 11:53:21 UTC  CROP  P26 P26_c01.jpg scan_box=34,1523,470,1738 size=700x345 on=page.jpg
2026-12-02 11:53:22 UTC  CROP  P27 P27_c01.jpg scan_box=26,1753,180,1898 size=700x659 on=page.jpg
2026-12-02 11:54:44 UTC  CROP  P25 P25_c03.jpg scan_box=11,695,447,1153 size=666x700 on=page.jpg
2026-12-02 11:55:58 UTC  READINGS  places=17 letters=31 seen_sha256=8817793bf4d0cd6378402a6da46d05595af457503273dbbad87bcdea247ded8c
2026-12-02 11:59:28 UTC  CROP  X01 X01_c01.jpg scan_box=1290,1738,1372,1817 size=700x674 on=G05
2026-12-02 11:59:29 UTC  CROP  P23 P23_c01.jpg scan_box=1150,1840,1250,1911 size=700x497 on=G05
2026-12-02 12:01:27 UTC  APPLY  places=17 changed=7 page_sha256=494bbd0e96c6160cd46e96790d1c84db167bcf0dfa34c2e97fa3b1fcdde23cb9 answers_sha256=15b3f1dfd5e7279d5a31718f7ab581003f9d9fae0da9065df7f3f07897c1a2d1 unknown_commands=0
2026-12-02 12:01:27 UTC  DONE  all conditions hold
2026-12-02 12:07:10 UTC  APPLY  places=17 changed=7 page_sha256=494bbd0e96c6160cd46e96790d1c84db167bcf0dfa34c2e97fa3b1fcdde23cb9 answers_sha256=15b3f1dfd5e7279d5a31718f7ab581003f9d9fae0da9065df7f3f07897c1a2d1 unknown_commands=0
2026-12-02 12:07:10 UTC  DONE  all conditions hold
2026-12-02 12:10:23 UTC  DONE  all conditions hold
```
