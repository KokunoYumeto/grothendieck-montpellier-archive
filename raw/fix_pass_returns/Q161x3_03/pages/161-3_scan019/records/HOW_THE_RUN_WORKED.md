# How the run worked: Q161x3_03_161-3_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_03_161-3_019

Page: cote 161-3, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:28 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=33
2026-12-02 09:26:03 UTC  CROP  P04 P04_c01.jpg scan_box=194,403,407,482 size=700x260
2026-12-02 09:26:03 UTC  CROP  P05 P05_c01.jpg scan_box=987,393,1060,457 size=700x614
2026-12-02 09:26:03 UTC  CROP  P06 P06_c01.jpg scan_box=1047,399,1117,449 size=700x500
2026-12-02 09:26:03 UTC  CROP  P08 P08_c01.jpg scan_box=193,490,273,544 size=700x472
2026-12-02 09:26:03 UTC  CROP  P09 P09_c01.jpg scan_box=665,476,732,535 size=700x616
2026-12-02 09:26:04 UTC  CROP  P10 P10_c01.jpg scan_box=602,551,789,622 size=700x266
2026-12-02 09:26:04 UTC  CROP  P10 P10_c02.jpg scan_box=781,547,1060,661 size=700x286
2026-12-02 09:26:04 UTC  CROP  P11 P11_c01.jpg scan_box=543,810,800,954 size=700x392
2026-12-02 09:26:04 UTC  CROP  P11 P11_c02.jpg scan_box=693,810,1001,915 size=700x239
2026-12-02 09:26:04 UTC  CROP  P11 P11_c03.jpg scan_box=1109,797,1416,874 size=700x176
2026-12-02 09:26:04 UTC  CROP  P12 P12_c01.jpg scan_box=354,954,700,1036 size=700x166
2026-12-02 09:26:04 UTC  CROP  P13 P13_c01.jpg scan_box=648,993,1016,1073 size=700x152
2026-12-02 09:26:05 UTC  CROP  P14 P14_c01.jpg scan_box=602,1176,735,1263 size=700x458
2026-12-02 09:26:05 UTC  CROP  P14 P14_c02.jpg scan_box=963,1160,1182,1250 size=700x288
2026-12-02 09:26:05 UTC  CROP  P15 P15_c01.jpg scan_box=1396,1215,1583,1293 size=700x292
2026-12-02 09:26:05 UTC  CROP  P16 P16_c01.jpg scan_box=607,1345,898,1488 size=700x344
2026-12-02 09:26:05 UTC  CROP  P17 P17_c01.jpg scan_box=220,1517,592,1589 size=700x135
2026-12-02 09:26:05 UTC  CROP  P19 P19_c01.jpg scan_box=260,1588,597,1701 size=700x235
2026-12-02 09:26:05 UTC  CROP  P20 P20_c01.jpg scan_box=1069,1682,1263,1741 size=700x213
2026-12-02 09:26:06 UTC  CROP  P21 P21_c01.jpg scan_box=1515,1668,1703,1730 size=700x231
2026-12-02 09:26:06 UTC  CROP  P22 P22_c01.jpg scan_box=916,1746,1028,1828 size=700x512
2026-12-02 09:26:06 UTC  CROP  P23 P23_c01.jpg scan_box=287,1808,538,1892 size=700x234
2026-12-02 09:26:06 UTC  CROP  P27 P27_c01.jpg scan_box=983,1847,1299,1919 size=700x159
2026-12-02 09:26:06 UTC  CROP  P28 P28_c01.jpg scan_box=1379,1820,1675,1895 size=700x177
2026-12-02 09:26:06 UTC  CROP  P29 P29_c01.jpg scan_box=633,1965,979,2048 size=700x168 on=G06
2026-12-02 09:26:07 UTC  CROP  P30 P30_c01.jpg scan_box=1159,2016,1243,2076 size=700x500
2026-12-02 09:26:07 UTC  CROP  P32 P32_c01.jpg scan_box=858,2094,939,2141 size=700x406
2026-12-02 09:28:19 UTC  READINGS  places=23 letters=46 seen_sha256=bcbed3e6df2a79a83e391908d7e4a952eee3e07b65a2c3e820cd67c6b259f42f
2026-12-02 09:30:15 UTC  CROP  P27 P27_c02.jpg scan_box=1159,1846,1292,1909 size=700x332
2026-12-02 09:30:15 UTC  CROP  P16 P16_c02.jpg scan_box=1020,1320,1169,1406 size=700x404
2026-12-02 09:30:15 UTC  CROP  P19 P19_c02.jpg scan_box=791,1584,857,1650 size=700x700
2026-12-02 09:32:04 UTC  APPLY  places=23 changed=6 page_sha256=9b3f314cb6015c4606e7b6a0ee1cd60f0c4d45f4dc5b0bfcec37f0c5f0f3cd6c answers_sha256=03b7ab2ce8c49de0c10ab7aaa79deb854d608498dfde4235fa46824bfba3d2b4 unknown_commands=0
2026-12-02 09:32:04 UTC  DONE  all conditions hold
2026-12-02 09:40:13 UTC  APPLY  places=23 changed=7 page_sha256=3568dc1515e3060f7502d6b538642791798c591a383778f50deae8f0337b5f51 answers_sha256=f6ac6067ace9ab5586b63c4c24239c3f589ef53fa39af691b84faae223c707c8 unknown_commands=0
2026-12-02 09:40:13 UTC  DONE  all conditions hold
2026-12-02 09:49:51 UTC  DONE  all conditions hold
```
