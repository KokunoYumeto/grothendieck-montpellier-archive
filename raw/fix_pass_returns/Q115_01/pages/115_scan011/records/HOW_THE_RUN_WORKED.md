# How the run worked: Q115_01_115_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q115_01_115_011

Page: cote 115, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 20:07:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:38:55 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=18
2026-12-02 19:40:38 UTC  CROP  P01 P01_c01.jpg scan_box=205,66,346,167 size=700x501 on=page.jpg
2026-12-02 19:40:39 UTC  CROP  P02 P02_c01.jpg scan_box=208,196,458,328 size=700x370
2026-12-02 19:40:39 UTC  CROP  P03 P03_c01.jpg scan_box=810,166,1037,331 size=700x509
2026-12-02 19:40:39 UTC  CROP  P04 P04_c01.jpg scan_box=1071,183,1514,366 size=700x289
2026-12-02 19:40:40 UTC  CROP  P06 P06_c01.jpg scan_box=307,486,402,625 size=478x700
2026-12-02 19:40:40 UTC  CROP  P08 P08_c01.jpg scan_box=282,667,367,729 size=700x511
2026-12-02 19:40:41 UTC  CROP  P10 P10_c01.jpg scan_box=970,699,1301,801 size=700x216
2026-12-02 19:40:41 UTC  CROP  P12 P12_c01.jpg scan_box=637,1048,992,1250 size=700x398
2026-12-02 19:40:41 UTC  CROP  P13 P13_c01.jpg scan_box=632,1271,754,1367 size=700x551
2026-12-02 19:40:42 UTC  CROP  P14 P14_c01.jpg scan_box=553,1375,760,1505 size=700x440
2026-12-02 19:40:42 UTC  CROP  P14 P14_c02.jpg scan_box=625,1399,984,1674 size=700x536
2026-12-02 19:40:42 UTC  CROP  P15 P15_c01.jpg scan_box=547,1706,874,1796 size=700x193
2026-12-02 19:40:42 UTC  CROP  P15 P15_c02.jpg scan_box=1053,1683,1265,1792 size=700x360
2026-12-02 19:40:43 UTC  CROP  P16 P16_c01.jpg scan_box=302,1852,546,1928 size=700x218
2026-12-02 19:40:43 UTC  CROP  P17 P17_c01.jpg scan_box=1203,1826,1497,1907 size=700x193
2026-12-02 19:40:43 UTC  CROP  P18 P18_c01.jpg scan_box=638,1948,768,2065 size=700x630
2026-12-02 19:40:44 UTC  CROP  P18 P18_c02.jpg scan_box=963,2005,1289,2106 size=700x217
2026-12-02 19:42:54 UTC  READINGS  places=14 letters=28 seen_sha256=151d271dd1eee979b6847e361203dc2db9cbd8cb9f092370301f52ae0943204c
2026-12-02 19:43:29 UTC  CROP  P12 P12_c02.jpg scan_box=430,991,751,1090 size=700x216
2026-12-02 19:43:30 UTC  CROP  P14 P14_c03.jpg scan_box=947,1355,1097,1599 size=430x700
2026-12-02 19:43:30 UTC  CROP  P18 P18_c03.jpg scan_box=965,2012,1093,2109 size=700x530
2026-12-02 19:45:45 UTC  APPLY  places=14 changed=8 page_sha256=1dc75a02f427667b03c099e5d0229c37e659e046535418b7db2bd1d2702c325b answers_sha256=53b73b9de21f4523112734914fc95065d8ebcba30c46debab6afaadb4d11eba3 unknown_commands=0
2026-12-02 19:45:45 UTC  DONE  all conditions hold
2026-12-02 20:07:00 UTC  DONE  all conditions hold
```
