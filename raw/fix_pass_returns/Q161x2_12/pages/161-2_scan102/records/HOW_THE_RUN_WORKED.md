# How the run worked: Q161x2_12_161-2_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_12_161-2_102

Page: cote 161-2, scan 102. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 7 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:55 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=40
2026-12-02 08:51:55 UTC  CROP  P02 P02_c01.jpg scan_box=237,176,344,247 size=700x464
2026-12-02 08:51:55 UTC  CROP  P03 P03_c01.jpg scan_box=386,251,492,311 size=700x396
2026-12-02 08:51:56 UTC  CROP  P05 P05_c01.jpg scan_box=1413,311,1551,396 size=700x431
2026-12-02 08:51:56 UTC  CROP  P07 P07_c01.jpg scan_box=388,490,514,551 size=700x339
2026-12-02 08:51:56 UTC  CROP  P08 P08_c01.jpg scan_box=738,478,923,557 size=700x299
2026-12-02 08:51:56 UTC  CROP  P12 P12_c01.jpg scan_box=315,732,411,812 size=700x583
2026-12-02 08:51:56 UTC  CROP  P14 P14_c01.jpg scan_box=1016,725,1186,796 size=700x292
2026-12-02 08:51:56 UTC  CROP  P15 P15_c01.jpg scan_box=556,795,780,875 size=700x250
2026-12-02 08:51:57 UTC  CROP  P16 P16_c01.jpg scan_box=1127,794,1206,865 size=700x629
2026-12-02 08:51:57 UTC  CROP  P18 P18_c01.jpg scan_box=1259,890,1350,970 size=700x615
2026-12-02 08:51:57 UTC  CROP  P20 P20_c01.jpg scan_box=1140,937,1428,1018 size=700x197
2026-12-02 08:51:57 UTC  CROP  P21 P21_c01.jpg scan_box=496,1016,721,1088 size=700x224
2026-12-02 08:51:57 UTC  CROP  P24 P24_c01.jpg scan_box=430,1219,552,1287 size=700x390
2026-12-02 08:51:57 UTC  CROP  P28 P28_c01.jpg scan_box=1498,1292,1663,1356 size=700x272
2026-12-02 08:51:57 UTC  CROP  P31 P31_c01.jpg scan_box=841,1407,1257,1508 size=700x170
2026-12-02 08:51:58 UTC  CROP  P32 P32_c01.jpg scan_box=761,1490,991,1570 size=700x243
2026-12-02 08:51:58 UTC  CROP  P34 P34_c01.jpg scan_box=1002,1633,1164,1725 size=700x398
2026-12-02 08:51:58 UTC  CROP  P35 P35_c01.jpg scan_box=272,1788,895,1869 size=700x91
2026-12-02 08:51:58 UTC  CROP  P36 P36_c01.jpg scan_box=957,1765,1061,1845 size=700x538
2026-12-02 08:51:58 UTC  CROP  P39 P39_c01.jpg scan_box=1169,1850,1573,1933 size=700x144
2026-12-02 08:51:58 UTC  CROP  P41 P41_c01.jpg scan_box=11,584,201,751 size=700x615
2026-12-02 08:53:26 UTC  READINGS  places=21 letters=40 seen_sha256=229eff0aceac2315d9ba7c0019908fd19650278683e83764e1858e184add7537
2026-12-02 08:54:56 UTC  CROP  P08 P08_c02.jpg scan_box=1018,471,1267,550 size=700x222
2026-12-02 08:54:56 UTC  CROP  P39 P39_c02.jpg scan_box=1058,1851,1330,1922 size=700x183
2026-12-02 08:56:13 UTC  CROP  X01 X01_c01.jpg scan_box=307,117,600,266 size=700x356 on=G01
2026-12-02 08:58:17 UTC  APPLY  places=21 changed=6 page_sha256=e6da0ff4a8b026cf9bfba4b8f48fcba0194a5fc1b5934cf5b664fee0dc4f171e answers_sha256=2c1d0c4797d9c034849201dacf3071a005f3d1b4d78ee6c75ccbf84bc7b880db unknown_commands=0
2026-12-02 08:58:17 UTC  DONE  all conditions hold
2026-12-02 08:59:34 UTC  APPLY  places=21 changed=6 page_sha256=e6da0ff4a8b026cf9bfba4b8f48fcba0194a5fc1b5934cf5b664fee0dc4f171e answers_sha256=2c1d0c4797d9c034849201dacf3071a005f3d1b4d78ee6c75ccbf84bc7b880db unknown_commands=0
2026-12-02 08:59:34 UTC  DONE  all conditions hold
2026-12-02 09:03:48 UTC  DONE  all conditions hold
```
