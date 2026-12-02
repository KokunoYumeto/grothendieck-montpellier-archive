# How the run worked: Q101_04_101_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_04_101_025

Page: cote 101, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:52 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=22
2026-12-02 11:51:10 UTC  CROP  P01 P01_c01.jpg scan_box=390,62,496,128 size=700x436
2026-12-02 11:51:10 UTC  CROP  P02 P02_c01.jpg scan_box=756,57,1016,137 size=700x215
2026-12-02 11:51:10 UTC  CROP  P03 P03_c01.jpg scan_box=1316,57,1469,156 size=700x453
2026-12-02 11:51:10 UTC  CROP  P04 P04_c01.jpg scan_box=1468,105,1538,158 size=700x530
2026-12-02 11:51:10 UTC  CROP  P05 P05_c01.jpg scan_box=1650,322,1717,393 size=661x700 on=page.jpg
2026-12-02 11:51:10 UTC  CROP  P08 P08_c01.jpg scan_box=440,621,514,691 size=700x662
2026-12-02 11:51:11 UTC  CROP  P09 P09_c01.jpg scan_box=464,684,578,756 size=700x442
2026-12-02 11:51:11 UTC  CROP  P10 P10_c01.jpg scan_box=374,954,457,1015 size=700x514
2026-12-02 11:51:11 UTC  CROP  P11 P11_c01.jpg scan_box=727,941,903,1020 size=700x314
2026-12-02 11:51:11 UTC  CROP  P12 P12_c01.jpg scan_box=826,1025,1012,1089 size=700x241
2026-12-02 11:51:11 UTC  CROP  P14 P14_c01.jpg scan_box=400,1287,536,1358 size=700x365
2026-12-02 11:51:11 UTC  CROP  P15 P15_c01.jpg scan_box=503,1520,704,1598 size=700x272
2026-12-02 11:51:12 UTC  CROP  P16 P16_c01.jpg scan_box=383,1718,754,1797 size=700x149
2026-12-02 11:51:12 UTC  CROP  P17 P17_c01.jpg scan_box=914,1726,1081,1795 size=700x289
2026-12-02 11:51:12 UTC  CROP  P18 P18_c01.jpg scan_box=1326,1844,1458,1907 size=700x334
2026-12-02 11:51:12 UTC  CROP  P19 P19_c01.jpg scan_box=428,1914,582,2004 size=700x409
2026-12-02 11:51:12 UTC  CROP  P20 P20_c01.jpg scan_box=498,2052,1050,2118 size=700x84
2026-12-02 11:51:12 UTC  CROP  P21 P21_c01.jpg scan_box=873,2015,1081,2094 size=700x266
2026-12-02 11:51:13 UTC  CROP  P22 P22_c01.jpg scan_box=519,2109,711,2170 size=700x222
2026-12-02 11:51:13 UTC  CROP  P23 P23_c01.jpg scan_box=51,1656,421,1971 size=700x596 on=page.jpg
2026-12-02 11:52:48 UTC  READINGS  places=20 letters=38 seen_sha256=adb6716e7fe8c51e72c1dc70e9d5da7ff23c5af5e6d143a6ecbb027a18d0aa3a
2026-12-02 11:54:18 UTC  CROP  P18 P18_c02.jpg scan_box=1371,2108,1499,2191 size=700x454 on=G05
2026-12-02 11:55:29 UTC  APPLY  places=20 changed=6 page_sha256=4c70d9a4997e2982443ccc6a9a2ac0f0f8b1228b5ed4d35de4e8cf913c19d731 answers_sha256=0bffe35b515ce02105f1f2d533ef38ddcbc9415ce9976391440ce329489a5142 unknown_commands=0
2026-12-02 11:55:29 UTC  DONE  all conditions hold
2026-12-02 12:03:43 UTC  APPLY  places=20 changed=6 page_sha256=ce29cfe625dc41afcae29863688498494d13232bc50066251a79c09b1626f0ff answers_sha256=53f4f53052c3af986c8af71cbb0f4ed50202378b211057e970b9e74c6e821b2a unknown_commands=0
2026-12-02 12:03:44 UTC  DONE  all conditions hold
2026-12-02 12:05:48 UTC  DONE  all conditions hold
```
