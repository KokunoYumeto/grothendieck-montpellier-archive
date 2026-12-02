# How the run worked: Q83_03_83_191

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_03_83_191

Page: cote 83, scan 191. Written by tools/done.py from out/progress.log, 2026-12-02 19:29:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:23:47 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-02 19:24:36 UTC  CROP  P01 P01_c01.jpg scan_box=586,242,786,313 size=700x248
2026-12-02 19:24:36 UTC  CROP  P03 P03_c01.jpg scan_box=1158,589,1539,714 size=700x230
2026-12-02 19:24:37 UTC  CROP  P06 P06_c01.jpg scan_box=1257,969,1632,1039 size=700x131
2026-12-02 19:24:37 UTC  CROP  P08 P08_c01.jpg scan_box=1223,1103,1540,1213 size=700x243
2026-12-02 19:24:38 UTC  CROP  P10 P10_c01.jpg scan_box=420,1292,664,1357 size=700x186
2026-12-02 19:24:39 UTC  CROP  P14 P14_c01.jpg scan_box=447,1484,1022,1668 size=700x224
2026-12-02 19:24:39 UTC  CROP  P14 P14_c02.jpg scan_box=1252,1506,1632,1619 size=700x208
2026-12-02 19:24:40 UTC  CROP  P17 P17_c01.jpg scan_box=1319,2174,1617,2255 size=700x190
2026-12-02 19:25:19 UTC  CROP  P11 P11_c01.jpg scan_box=1256,1232,1352,1285 size=700x386
2026-12-02 19:25:20 UTC  CROP  P13 P13_c01.jpg scan_box=265,1425,415,1512 size=700x406
2026-12-02 19:25:21 UTC  CROP  P18 P18_c01.jpg scan_box=1075,1616,1667,1818 size=700x239 on=G04
2026-12-02 19:26:08 UTC  READINGS  places=10 letters=19 seen_sha256=d28b7de503527517a72446eadd9b81a1c258c32fad0d21a697e016ea7cf1b024
2026-12-02 19:27:30 UTC  CROP  X01 X01_c01.jpg scan_box=1546,1062,1657,1186 size=627x700 on=G03
2026-12-02 19:27:31 UTC  CROP  X02 X02_c01.jpg scan_box=1234,438,1437,549 size=700x383 on=G02
2026-12-02 19:29:21 UTC  APPLY  places=10 changed=6 page_sha256=f72bfa7ad37e188bf4dab541d1a0b54290c21dc764d19f8768da12e099e0fafd answers_sha256=4b09fd76a1c9dfb829a8adfc619300c76d28b96eeb8032f60f5b4848fb89b48a unknown_commands=0
2026-12-02 19:29:21 UTC  DONE  all conditions hold
```
