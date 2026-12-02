# How the run worked: Q121_12_121_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_12_121_071

Page: cote 121, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:10 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=40
2026-12-02 09:25:34 UTC  CROP  P01 P01_c01.jpg scan_box=823,45,1060,140 size=700x281
2026-12-02 09:25:34 UTC  CROP  P02 P02_c01.jpg scan_box=1426,49,1669,155 size=700x305
2026-12-02 09:25:34 UTC  CROP  P03 P03_c01.jpg scan_box=327,125,400,205 size=639x700
2026-12-02 09:25:34 UTC  CROP  P04 P04_c01.jpg scan_box=551,131,785,201 size=700x209
2026-12-02 09:25:35 UTC  CROP  P06 P06_c01.jpg scan_box=367,210,691,279 size=700x149
2026-12-02 09:25:35 UTC  CROP  P08 P08_c01.jpg scan_box=1280,206,1351,275 size=700x680
2026-12-02 09:25:35 UTC  CROP  P10 P10_c01.jpg scan_box=403,281,603,343 size=700x217
2026-12-02 09:25:35 UTC  CROP  P11 P11_c01.jpg scan_box=774,289,1098,425 size=700x294
2026-12-02 09:25:35 UTC  CROP  P12 P12_c01.jpg scan_box=636,286,741,342 size=700x373
2026-12-02 09:25:35 UTC  CROP  P14 P14_c01.jpg scan_box=651,416,843,490 size=700x270
2026-12-02 09:25:36 UTC  CROP  P16 P16_c01.jpg scan_box=988,415,1169,480 size=700x251
2026-12-02 09:25:36 UTC  CROP  P19 P19_c01.jpg scan_box=945,563,1204,636 size=700x197
2026-12-02 09:25:36 UTC  CROP  P21 P21_c01.jpg scan_box=504,762,605,826 size=700x444
2026-12-02 09:25:36 UTC  CROP  P26 P26_c01.jpg scan_box=1202,1263,1300,1341 size=700x557
2026-12-02 09:25:36 UTC  CROP  P27 P27_c01.jpg scan_box=357,1385,674,1461 size=700x168
2026-12-02 09:25:36 UTC  CROP  P29 P29_c01.jpg scan_box=375,1458,634,1539 size=700x219
2026-12-02 09:25:37 UTC  CROP  P30 P30_c01.jpg scan_box=368,1537,487,1627 size=700x529
2026-12-02 09:25:37 UTC  CROP  P33 P33_c01.jpg scan_box=552,1774,704,1842 size=700x313
2026-12-02 09:25:37 UTC  CROP  P35 P35_c01.jpg scan_box=1054,1717,1412,1806 size=700x174
2026-12-02 09:25:37 UTC  CROP  P36 P36_c01.jpg scan_box=454,1844,702,1944 size=700x282
2026-12-02 09:25:37 UTC  CROP  P39 P39_c01.jpg scan_box=338,2093,546,2182 size=700x300
2026-12-02 09:25:37 UTC  CROP  P40 P40_c01.jpg scan_box=334,2166,600,2301 size=700x355
2026-12-02 09:25:38 UTC  CROP  P41 P41_c01.jpg scan_box=1430,2275,1669,2356 size=700x237 on=G05
2026-12-02 09:25:38 UTC  CROP  P42 P42_c01.jpg scan_box=16,29,408,357 size=700x586
2026-12-02 09:25:38 UTC  CROP  P42 P42_c02.jpg scan_box=5,496,326,859 size=619x700
2026-12-02 09:25:38 UTC  CROP  P43 P43_c01.jpg scan_box=710,2026,1405,2105 size=700x80 on=G05
2026-12-02 09:25:38 UTC  CROP  P43 P43_c02.jpg scan_box=670,2280,1411,2353 size=700x69 on=G05
2026-12-02 09:26:53 UTC  CROP  P02 P02_c02.jpg scan_box=1203,46,1476,120 size=700x190
2026-12-02 09:26:53 UTC  CROP  P11 P11_c02.jpg scan_box=526,276,602,336 size=700x553
2026-12-02 09:26:54 UTC  CROP  P42 P42_c03.jpg scan_box=15,193,303,393 size=700x486
2026-12-02 09:26:54 UTC  CROP  P43 P43_c03.jpg scan_box=670,2106,1365,2266 size=700x161 on=G05
2026-12-02 09:27:47 UTC  READINGS  places=26 letters=51 seen_sha256=5f6caa3e7b8c49e5a5d7ee6f148d8c2c067299cfc2908476b875df24af97f140
2026-12-02 09:31:52 UTC  APPLY  places=26 changed=8 page_sha256=2ed53af99469aae2f5bf6966e45d8571d616a9d44573349ea14fcf75ac439c26 answers_sha256=c2e11479b808e02f68d8f15ac9b1ced1e9c08d6fe92900ecb5390ec10362f94b unknown_commands=0
2026-12-02 09:31:53 UTC  DONE  all conditions hold
2026-12-02 09:51:24 UTC  DONE  all conditions hold
```
