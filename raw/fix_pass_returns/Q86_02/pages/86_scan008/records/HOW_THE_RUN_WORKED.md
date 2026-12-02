# How the run worked: Q86_02_86_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_02_86_008

Page: cote 86, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:06:02 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=4
2026-12-02 09:07:09 UTC  CROP  P01 P01_c01.jpg scan_box=121,578,221,702 size=565x700 on=G02
2026-12-02 09:07:09 UTC  CROP  P02 P02_c01.jpg scan_box=604,123,665,174 size=700x585
2026-12-02 09:07:10 UTC  CROP  P03 P03_c01.jpg scan_box=317,319,394,384 size=700x591
2026-12-02 09:07:10 UTC  CROP  P04 P04_c01.jpg scan_box=884,297,940,373 size=516x700
2026-12-02 09:07:10 UTC  CROP  P05 P05_c01.jpg scan_box=341,573,393,639 size=552x700 on=G02
2026-12-02 09:07:10 UTC  CROP  P06 P06_c01.jpg scan_box=882,588,943,658 size=610x700 on=G02
2026-12-02 09:07:10 UTC  CROP  P07 P07_c01.jpg scan_box=610,768,676,839 size=651x700 on=G02
2026-12-02 09:07:10 UTC  CROP  P08 P08_c01.jpg scan_box=642,260,678,303 size=586x700
2026-12-02 09:07:11 UTC  CROP  P09 P09_c01.jpg scan_box=426,529,464,570 size=649x700 on=G02
2026-12-02 09:07:11 UTC  CROP  P10 P10_c01.jpg scan_box=824,559,865,595 size=700x615 on=G02
2026-12-02 09:07:11 UTC  CROP  P11 P11_c01.jpg scan_box=786,963,1178,1083 size=700x214
2026-12-02 09:07:11 UTC  CROP  P13 P13_c01.jpg scan_box=709,1927,865,2087 size=682x700 on=page.jpg
2026-12-02 09:08:03 UTC  READINGS  places=12 letters=23 seen_sha256=66f772f0bdb345c593310c5db87aacaee400326ef3eb9a8455b6497df27b511f
2026-12-02 09:08:38 UTC  CROP  P13 P13_c02.jpg scan_box=841,1360,1316,1823 size=700x682 on=page.jpg
2026-12-02 09:08:38 UTC  CROP  P13 P13_c03.jpg scan_box=51,1651,722,2298 size=700x675 on=page.jpg
2026-12-02 09:08:38 UTC  CROP  P13 P13_c04.jpg scan_box=1172,1528,1607,2306 size=391x700 on=page.jpg
2026-12-02 09:10:19 UTC  APPLY  places=12 changed=1 page_sha256=f5f9f4efeb6e2368ea8fcdc716c6963f4c6550a63d7b24fbbe3d761533288bc8 answers_sha256=0a5baf15788f04b3eb19904abf8b29b0bd4115a1f8d49e87becebcaa44dfdbe4 unknown_commands=0
2026-12-02 09:10:19 UTC  DONE  all conditions hold
2026-12-02 09:44:57 UTC  DONE  all conditions hold
```
