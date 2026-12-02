# How the run worked: Q107_02_107_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_02_107_022

Page: cote 107, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:59 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=4
2026-12-02 12:36:02 UTC  CROP  P01 P01_c01.jpg scan_box=1548,1232,1923,1918 size=383x700
2026-12-02 12:36:02 UTC  CROP  P01 P01_c02.jpg scan_box=827,877,1297,1508 size=521x700
2026-12-02 12:36:02 UTC  CROP  P02 P02_c01.jpg scan_box=47,192,446,533 size=700x598
2026-12-02 12:36:02 UTC  CROP  P03 P03_c01.jpg scan_box=462,403,638,624 size=557x700
2026-12-02 12:36:03 UTC  CROP  P04 P04_c01.jpg scan_box=31,697,465,1065 size=700x594
2026-12-02 12:36:03 UTC  CROP  P05 P05_c01.jpg scan_box=346,817,531,1031 size=605x700
2026-12-02 12:36:03 UTC  CROP  P06 P06_c01.jpg scan_box=182,1353,437,1482 size=700x354 on=G01
2026-12-02 12:36:04 UTC  CROP  P07 P07_c01.jpg scan_box=185,1441,268,1676 size=247x700 on=G01
2026-12-02 12:36:04 UTC  CROP  P08 P08_c01.jpg scan_box=353,1446,441,1674 size=270x700 on=G01
2026-12-02 12:36:04 UTC  CROP  P09 P09_c01.jpg scan_box=251,1424,389,1626 size=478x700 on=G01
2026-12-02 12:36:05 UTC  CROP  P10 P10_c01.jpg scan_box=1496,125,1940,806 size=456x700 on=G01
2026-12-02 12:37:03 UTC  CROP  P02 P02_c02.jpg scan_box=64,251,159,382 size=508x700
2026-12-02 12:37:03 UTC  CROP  P02 P02_c03.jpg scan_box=381,329,463,441 size=512x700
2026-12-02 12:37:04 UTC  CROP  P05 P05_c02.jpg scan_box=109,1145,441,1321 size=700x371 on=G01
2026-12-02 12:38:22 UTC  READINGS  places=10 letters=19 seen_sha256=ac5299ae4dda5e801350bd7289a652cfd9cdaead7e97a7fa31a02f422d78533b
2026-12-02 12:40:03 UTC  CROP  P10 P10_c02.jpg scan_box=35,685,166,799 size=700x609 on=G01
2026-12-02 12:41:45 UTC  APPLY  places=10 changed=5 page_sha256=ef180b6ef553c75e7075561f5c94bc16ee624a37a4a08b1b2ab09c5951dc9de4 answers_sha256=1472e5205f9ce5a23c166f0d54a1e7edf4372e19a1c6fcdb8419c4e361f4ac3f unknown_commands=0
2026-12-02 12:41:45 UTC  DONE  all conditions hold
2026-12-02 13:03:16 UTC  DONE  all conditions hold
```
