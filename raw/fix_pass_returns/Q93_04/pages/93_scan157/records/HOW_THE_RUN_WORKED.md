# How the run worked: Q93_04_93_157

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_04_93_157

Page: cote 93, scan 157. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:10 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=30
2026-12-02 09:25:38 UTC  CROP  P01 P01_c01.jpg scan_box=806,80,941,143 size=700x327
2026-12-02 09:25:38 UTC  CROP  P03 P03_c01.jpg scan_box=720,174,847,231 size=700x314
2026-12-02 09:25:38 UTC  CROP  P04 P04_c01.jpg scan_box=569,258,703,333 size=700x392
2026-12-02 09:25:38 UTC  CROP  P05 P05_c01.jpg scan_box=417,333,614,419 size=700x306
2026-12-02 09:25:38 UTC  CROP  P07 P07_c01.jpg scan_box=1060,362,1379,429 size=700x147
2026-12-02 09:25:38 UTC  CROP  P07 P07_c02.jpg scan_box=1369,347,1550,437 size=700x348
2026-12-02 09:25:39 UTC  CROP  P08 P08_c01.jpg scan_box=494,475,559,543 size=669x700
2026-12-02 09:25:39 UTC  CROP  P09 P09_c01.jpg scan_box=1335,353,1664,517 size=700x349
2026-12-02 09:25:39 UTC  CROP  P10 P10_c01.jpg scan_box=675,544,912,622 size=700x230
2026-12-02 09:25:39 UTC  CROP  P12 P12_c01.jpg scan_box=882,626,1034,709 size=700x382
2026-12-02 09:25:39 UTC  CROP  P14 P14_c01.jpg scan_box=650,753,970,823 size=700x153
2026-12-02 09:25:39 UTC  CROP  P15 P15_c01.jpg scan_box=827,820,915,885 size=700x517
2026-12-02 09:25:40 UTC  CROP  P16 P16_c01.jpg scan_box=536,910,744,1019 size=700x367
2026-12-02 09:25:40 UTC  CROP  P17 P17_c01.jpg scan_box=779,941,899,994 size=700x309
2026-12-02 09:25:40 UTC  CROP  P18 P18_c01.jpg scan_box=688,988,1033,1090 size=700x207
2026-12-02 09:25:40 UTC  CROP  P19 P19_c01.jpg scan_box=783,1139,885,1219 size=700x549
2026-12-02 09:25:40 UTC  CROP  P20 P20_c01.jpg scan_box=912,1121,986,1184 size=700x596
2026-12-02 09:25:40 UTC  CROP  P21 P21_c01.jpg scan_box=760,1239,1552,1323 size=700x74
2026-12-02 09:25:41 UTC  CROP  P22 P22_c01.jpg scan_box=554,1382,638,1441 size=700x492
2026-12-02 09:25:41 UTC  CROP  P24 P24_c01.jpg scan_box=687,1601,1196,1717 size=700x160
2026-12-02 09:25:41 UTC  CROP  P27 P27_c01.jpg scan_box=1193,1740,1331,1805 size=700x330
2026-12-02 09:25:41 UTC  CROP  P28 P28_c01.jpg scan_box=372,1871,537,1939 size=700x288
2026-12-02 09:25:41 UTC  CROP  P29 P29_c01.jpg scan_box=811,1899,969,1971 size=700x319
2026-12-02 09:25:41 UTC  CROP  P30 P30_c01.jpg scan_box=677,1989,879,2082 size=700x322
2026-12-02 09:25:42 UTC  CROP  P30 P30_c02.jpg scan_box=895,1964,1385,2063 size=700x141
2026-12-02 09:27:21 UTC  READINGS  places=23 letters=46 seen_sha256=63a70331be31aa9fef403d527550a812714067c902fe06d41a02419423c5ccc0
2026-12-02 09:29:37 UTC  CROP  P03 P03_c02.jpg scan_box=344,275,438,344 size=700x514
2026-12-02 09:30:58 UTC  CROP  X01 X01_c01.jpg scan_box=964,74,1174,154 size=700x267 on=G01
2026-12-02 09:32:20 UTC  APPLY  places=23 changed=7 page_sha256=a4b4b152727feb6eed493f52ee442bd30b9febc6b7770642b879f6cad7ac3600 answers_sha256=46ba1b8751cc549dc62944df04fd401010d8281f2ee6e694366c65f305803484 unknown_commands=0
2026-12-02 09:32:20 UTC  DONE  all conditions hold
2026-12-02 09:47:18 UTC  DONE  all conditions hold
```
