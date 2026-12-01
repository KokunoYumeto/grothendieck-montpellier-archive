# How the run worked: FIXA11_43_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA11_43_074

Page: cote 43, scan 74. Written by tools/done.py from out/progress.log, 2026-12-01 11:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:33:08 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=0
2026-12-01 10:33:31 UTC  CROP  P01 P01_c01.jpg scan_box=644,67,856,114 size=700x155
2026-12-01 10:33:31 UTC  CROP  P02 P02_c01.jpg scan_box=784,136,870,224 size=684x700
2026-12-01 10:33:32 UTC  CROP  P02 P02_c02.jpg scan_box=890,146,1181,223 size=700x185
2026-12-01 10:33:32 UTC  CROP  P03 P03_c01.jpg scan_box=574,251,784,343 size=700x307 on=page.jpg
2026-12-01 10:33:33 UTC  CROP  P03 P03_c02.jpg scan_box=1282,232,1629,434 size=700x407 on=page.jpg
2026-12-01 10:33:33 UTC  CROP  P04 P04_c01.jpg scan_box=751,339,897,404 size=700x312
2026-12-01 10:33:33 UTC  CROP  P05 P05_c01.jpg scan_box=368,415,450,493 size=700x666
2026-12-01 10:33:34 UTC  CROP  P06 P06_c01.jpg scan_box=1022,607,1107,697 size=661x700
2026-12-01 10:33:56 UTC  CROP  P07 P07_c01.jpg scan_box=355,732,504,805 size=700x343
2026-12-01 10:33:56 UTC  CROP  P09 P09_c01.jpg scan_box=731,824,806,896 size=700x672
2026-12-01 10:33:57 UTC  CROP  P09 P09_c02.jpg scan_box=935,825,1024,904 size=700x621
2026-12-01 10:33:57 UTC  CROP  P10 P10_c01.jpg scan_box=742,924,825,1014 size=646x700 on=G03
2026-12-01 10:33:58 UTC  CROP  P11 P11_c01.jpg scan_box=955,1064,1652,1164 size=700x100 on=G03
2026-12-01 10:33:58 UTC  CROP  P13 P13_c01.jpg scan_box=797,1285,897,1401 size=603x700
2026-12-01 10:33:59 UTC  CROP  P13 P13_c02.jpg scan_box=993,1284,1177,1398 size=700x434
2026-12-01 10:33:59 UTC  CROP  P15 P15_c01.jpg scan_box=1291,1397,1374,1483 size=676x700
2026-12-01 10:34:19 UTC  READINGS  places=15 letters=21 seen_sha256=7f7797ccd18260e37a39139c5c0727bb9e76f9f83f52f4edb6d7858c9d702e61
2026-12-01 10:34:27 UTC  CROP  P04 P04_c02.jpg scan_box=344,340,893,422 size=700x105
2026-12-01 10:34:27 UTC  CROP  P09 P09_c03.jpg scan_box=612,818,1149,945 size=700x166 on=page.jpg
2026-12-01 10:34:59 UTC  APPLY  places=15 changed=10 page_sha256=f59d1d47dc9342a3445593c5954d87e79f0554811f99f94894c7860db191dea6 answers_sha256=66a34bb46314964d98da9733b7b553e7d29d0f3c67af7e348f118b12562f613d unknown_commands=0
2026-12-01 10:35:16 UTC  DONE  all conditions hold
2026-12-01 11:06:01 UTC  DONE  all conditions hold
```
