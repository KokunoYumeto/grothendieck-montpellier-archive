# How the run worked: Q127_02_127_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_02_127_011

Page: cote 127, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:10 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=24
2026-12-02 11:45:52 UTC  CROP  P01 P01_c01.jpg scan_box=175,122,370,221 size=700x355 on=page.jpg
2026-12-02 11:45:52 UTC  CROP  P02 P02_c01.jpg scan_box=589,367,794,478 size=700x379
2026-12-02 11:45:52 UTC  CROP  P02 P02_c02.jpg scan_box=1158,421,1616,541 size=700x183
2026-12-02 11:45:53 UTC  CROP  P02 P02_c03.jpg scan_box=604,590,769,685 size=700x403
2026-12-02 11:45:53 UTC  CROP  P03 P03_c01.jpg scan_box=754,723,1216,833 size=700x167
2026-12-02 11:45:53 UTC  CROP  P03 P03_c02.jpg scan_box=806,816,922,894 size=700x471
2026-12-02 11:45:53 UTC  CROP  P03 P03_c03.jpg scan_box=1037,1029,1240,1106 size=700x266
2026-12-02 11:45:53 UTC  CROP  P04 P04_c01.jpg scan_box=324,1273,693,1376 size=700x195
2026-12-02 11:45:54 UTC  CROP  P06 P06_c01.jpg scan_box=243,1397,383,1475 size=700x390
2026-12-02 11:45:54 UTC  CROP  P07 P07_c01.jpg scan_box=602,1369,751,1464 size=700x446
2026-12-02 11:45:54 UTC  CROP  P08 P08_c01.jpg scan_box=1109,1358,1312,1458 size=700x345
2026-12-02 11:45:54 UTC  CROP  P09 P09_c01.jpg scan_box=270,1477,475,1562 size=700x290
2026-12-02 11:45:54 UTC  CROP  P10 P10_c01.jpg scan_box=42,1550,454,1831 size=700x477
2026-12-02 11:45:55 UTC  CROP  P11 P11_c01.jpg scan_box=521,1479,896,1839 size=700x672
2026-12-02 11:45:55 UTC  CROP  P12 P12_c01.jpg scan_box=1276,1472,1408,1550 size=700x414
2026-12-02 11:45:55 UTC  CROP  P13 P13_c01.jpg scan_box=1012,1563,1102,1629 size=700x513
2026-12-02 11:45:55 UTC  CROP  P16 P16_c01.jpg scan_box=1080,1603,1257,1679 size=700x301
2026-12-02 11:45:55 UTC  CROP  P17 P17_c01.jpg scan_box=1072,1660,1266,1746 size=700x310
2026-12-02 11:45:56 UTC  CROP  P20 P20_c01.jpg scan_box=1319,1839,1419,1892 size=700x371
2026-12-02 11:45:56 UTC  CROP  P24 P24_c01.jpg scan_box=1219,2055,1330,2115 size=700x378
2026-12-02 11:47:15 UTC  CROP  P02 P02_c04.jpg scan_box=925,529,1155,599 size=700x213
2026-12-02 11:47:15 UTC  CROP  P03 P03_c04.jpg scan_box=1294,811,1457,904 size=700x399
2026-12-02 11:47:15 UTC  CROP  X01 X01_c01.jpg scan_box=750,1263,858,1372 size=694x700 on=G03
2026-12-02 11:48:17 UTC  READINGS  places=16 letters=32 seen_sha256=7b2b59eecfd2f4943091b308ce1d08f829dcb1ad8d0bf53ec014aaf47cf8629b
2026-12-02 11:51:44 UTC  APPLY  places=16 changed=7 page_sha256=e86f4c67556b5b83fadf5005fcdb1012a4e304f4b4c9dab2b72d159958cf9f96 answers_sha256=963f33ba9ad95a6b5a1c28dd8c9dd9f5d9053f79254f7132ba47e242d1b923f9 unknown_commands=0
2026-12-02 11:51:44 UTC  DONE  all conditions hold
2026-12-02 12:01:18 UTC  DONE  all conditions hold
```
