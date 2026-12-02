# How the run worked: Q89_01_89_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_01_89_003

Page: cote 89, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |
| kept, without a close-up | 4 |

Changed without a close-up: P02 (none (G01 x0.92)).

## The log

```
2026-12-02 09:10:01 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=23
2026-12-02 09:11:23 UTC  CROP  P01 P01_c01.jpg scan_box=640,252,919,329 size=700x193
2026-12-02 09:11:24 UTC  CROP  P03 P03_c01.jpg scan_box=1194,329,1653,421 size=700x140
2026-12-02 09:11:24 UTC  CROP  P05 P05_c01.jpg scan_box=178,652,262,704 size=700x433
2026-12-02 09:11:25 UTC  CROP  P06 P06_c01.jpg scan_box=776,635,877,700 size=700x450
2026-12-02 09:11:25 UTC  CROP  P10 P10_c01.jpg scan_box=991,845,1275,1021 size=700x434
2026-12-02 09:11:26 UTC  CROP  P12 P12_c01.jpg scan_box=927,1015,1042,1106 size=700x554
2026-12-02 09:11:26 UTC  CROP  P14 P14_c01.jpg scan_box=1481,1152,1667,1256 size=700x391
2026-12-02 09:11:26 UTC  CROP  P15 P15_c01.jpg scan_box=407,1298,522,1374 size=700x463
2026-12-02 09:11:27 UTC  CROP  P16 P16_c01.jpg scan_box=829,1271,928,1356 size=700x601
2026-12-02 09:11:27 UTC  CROP  P18 P18_c01.jpg scan_box=186,1453,301,1596 size=563x700
2026-12-02 09:11:27 UTC  CROP  P19 P19_c01.jpg scan_box=855,1587,1004,1682 size=700x446
2026-12-02 09:11:28 UTC  CROP  P21 P21_c01.jpg scan_box=1215,1784,1395,1881 size=700x377
2026-12-02 09:11:28 UTC  CROP  P23 P23_c01.jpg scan_box=641,2197,838,2323 size=700x448
2026-12-02 09:11:29 UTC  CROP  P23 P23_c02.jpg scan_box=1284,2195,1628,2311 size=700x236
2026-12-02 09:11:29 UTC  CROP  P24 P24_c01.jpg scan_box=15,716,571,1253 size=700x676 on=page.jpg
2026-12-02 09:11:29 UTC  CROP  P25 P25_c01.jpg scan_box=1358,884,1670,1080 size=700x440 on=page.jpg
2026-12-02 09:12:21 UTC  READINGS  places=20 letters=40 seen_sha256=93510d4d0c8829640bedb7a689a02311919e6fc8f4dad283e0e798e1a21cf68c
2026-12-02 09:12:40 UTC  CROP  P24 P24_c02.jpg scan_box=1366,892,1666,1064 size=700x401 on=page.jpg
2026-12-02 09:12:41 UTC  CROP  P25 P25_c02.jpg scan_box=19,716,571,1249 size=700x676 on=page.jpg
2026-12-02 09:13:50 UTC  CROP  X01 X01_c01.jpg scan_box=1214,639,1331,706 size=700x401 on=G02
2026-12-02 09:14:59 UTC  APPLY  places=20 changed=6 page_sha256=ca65ffba7824202a9049b10bf94c398ab2058d448253b4aec75106559ab9f02d answers_sha256=e7cee1facd2123c7074ddd22e4b9a5a0532138e9e84e23814da3472bce499070 unknown_commands=0
2026-12-02 09:15:00 UTC  DONE  all conditions hold
2026-12-02 09:46:13 UTC  APPLY  places=20 changed=5 page_sha256=1327fc55c0c8784ec022e8378a5ac3875abc605ff14bdfd3563ea6e37be17d55 answers_sha256=e7cee1facd2123c7074ddd22e4b9a5a0532138e9e84e23814da3472bce499070 unknown_commands=0
2026-12-02 09:46:13 UTC  DONE  all conditions hold
2026-12-02 09:48:30 UTC  DONE  all conditions hold
2026-12-02 09:53:35 UTC  DONE  all conditions hold
```
