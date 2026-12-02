# How the run worked: Q33_08_33_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_08_33_104

Page: cote 33, scan 104. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:34 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=17
2026-12-02 11:41:01 UTC  CROP  P01 P01_c01.jpg scan_box=1198,86,1310,174 size=700x550
2026-12-02 11:41:01 UTC  CROP  P02 P02_c01.jpg scan_box=221,207,317,266 size=700x430
2026-12-02 11:41:01 UTC  CROP  P03 P03_c01.jpg scan_box=714,164,1123,277 size=700x193
2026-12-02 11:41:02 UTC  CROP  P04 P04_c01.jpg scan_box=164,361,404,482 size=700x353
2026-12-02 11:41:02 UTC  CROP  P05 P05_c01.jpg scan_box=1188,579,1501,665 size=700x192
2026-12-02 11:41:02 UTC  CROP  P06 P06_c01.jpg scan_box=546,660,937,772 size=700x201
2026-12-02 11:41:02 UTC  CROP  P06 P06_c02.jpg scan_box=1247,926,1486,1017 size=700x267
2026-12-02 11:41:02 UTC  CROP  P07 P07_c01.jpg scan_box=348,1163,727,1242 size=700x146
2026-12-02 11:41:03 UTC  CROP  P08 P08_c01.jpg scan_box=1106,1220,1621,1324 size=700x141
2026-12-02 11:41:03 UTC  CROP  P09 P09_c01.jpg scan_box=1144,1493,1334,1586 size=700x343
2026-12-02 11:41:03 UTC  CROP  P10 P10_c01.jpg scan_box=631,1599,925,1699 size=700x238 on=G04
2026-12-02 11:41:03 UTC  CROP  P13 P13_c01.jpg scan_box=921,1785,1262,1885 size=700x205
2026-12-02 11:41:03 UTC  CROP  P16 P16_c01.jpg scan_box=1315,1871,1693,1947 size=700x141
2026-12-02 11:41:04 UTC  CROP  P16 P16_c02.jpg scan_box=444,1967,592,2043 size=700x359
2026-12-02 11:41:04 UTC  CROP  P18 P18_c01.jpg scan_box=13,220,497,540 size=700x463 on=G01
2026-12-02 11:41:04 UTC  CROP  P19 P19_c01.jpg scan_box=15,753,322,1209 size=471x700 on=page.jpg
2026-12-02 11:42:06 UTC  READINGS  places=13 letters=25 seen_sha256=7ffe2104d20ee3b738bcbb4d45e1abd922793ed922f12b5863e3428c729d9809
2026-12-02 11:43:39 UTC  CROP  P18 P18_c02.jpg scan_box=38,349,332,544 size=700x464 on=G01
2026-12-02 11:43:39 UTC  CROP  P18 P18_c03.jpg scan_box=302,221,498,369 size=700x529 on=G01
2026-12-02 11:43:39 UTC  CROP  X01 X01_c01.jpg scan_box=1316,1876,1434,1949 size=700x433 on=G04
2026-12-02 11:47:03 UTC  APPLY  places=13 changed=6 page_sha256=adf416722dfe5d0770196c804ea30d8c7e7f6dc6bb2d42a75b8a51eb54d818cf answers_sha256=0ba692aa734d17a8c2bd5c93b86e3f6a9f1d7dc3f91b6f8e08ea45a0690a3352 unknown_commands=0
2026-12-02 11:47:03 UTC  DONE  all conditions hold
2026-12-02 12:13:47 UTC  DONE  all conditions hold
```
