# How the run worked: Q43_04_43_178

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_04_43_178

Page: cote 43, scan 178. Written by tools/done.py from out/progress.log, 2026-12-02 09:30:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:54:03 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=11
2026-12-02 08:55:33 UTC  CROP  P01 P01_c01.jpg scan_box=117,115,582,498 size=700x577
2026-12-02 08:55:33 UTC  CROP  P01 P01_c02.jpg scan_box=404,77,896,453 size=700x535
2026-12-02 08:55:33 UTC  CROP  P02 P02_c01.jpg scan_box=935,160,1412,530 size=700x543 on=G01
2026-12-02 08:55:33 UTC  CROP  P02 P02_c02.jpg scan_box=1235,375,1682,645 size=700x423
2026-12-02 08:55:33 UTC  CROP  P03 P03_c01.jpg scan_box=784,645,1420,714 size=700x76
2026-12-02 08:55:34 UTC  CROP  P04 P04_c01.jpg scan_box=471,768,964,942 size=700x247
2026-12-02 08:55:34 UTC  CROP  P04 P04_c02.jpg scan_box=323,918,763,1134 size=700x344
2026-12-02 08:55:34 UTC  CROP  P05 P05_c01.jpg scan_box=163,1281,905,1409 size=700x121 on=G05
2026-12-02 08:55:34 UTC  CROP  P05 P05_c02.jpg scan_box=212,1401,898,1494 size=700x95 on=G05
2026-12-02 08:55:34 UTC  CROP  P06 P06_c01.jpg scan_box=268,1436,347,1500 size=700x567 on=G05
2026-12-02 08:55:34 UTC  CROP  P07 P07_c01.jpg scan_box=384,1471,762,1616 size=700x269
2026-12-02 08:55:35 UTC  CROP  P08 P08_c01.jpg scan_box=493,1582,857,1720 size=700x265
2026-12-02 08:55:35 UTC  CROP  P09 P09_c01.jpg scan_box=590,1896,810,1988 size=700x293 on=G06
2026-12-02 08:55:35 UTC  CROP  P10 P10_c01.jpg scan_box=506,1982,706,2038 size=700x196
2026-12-02 08:55:35 UTC  CROP  P11 P11_c01.jpg scan_box=830,1865,1431,2042 size=700x206
2026-12-02 08:55:35 UTC  CROP  P12 P12_c01.jpg scan_box=1060,963,1666,1237 size=700x317 on=G03
2026-12-02 08:55:35 UTC  CROP  P13 P13_c01.jpg scan_box=15,1743,202,1942 size=658x700 on=page.jpg
2026-12-02 08:57:36 UTC  READINGS  places=13 letters=24 seen_sha256=8d9c993d28e26d1f37db17519d60da43bb5f7f89cd16eebad39a26c0ed1cb46d
2026-12-02 08:59:59 UTC  CROP  P13 P13_c02.jpg scan_box=1454,1896,1668,2049 size=700x500 on=G06
2026-12-02 09:03:58 UTC  APPLY  places=13 changed=12 page_sha256=478500bb33e7ad47111fd871b7f81f3246c39c951b514905c7c2bfaa20cc55d0 answers_sha256=cef0e9a853cf25cf4bd73ea4dfb3ca6b07d19fe34ff56083a8d062a039f7bbb4 unknown_commands=0
2026-12-02 09:03:58 UTC  DONE  all conditions hold
2026-12-02 09:30:47 UTC  DONE  all conditions hold
```
