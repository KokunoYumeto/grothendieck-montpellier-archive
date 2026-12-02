# How the run worked: Q89_03_89_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_03_89_014

Page: cote 89, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:17 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=25
2026-12-02 12:20:30 UTC  CROP  P01 P01_c01.jpg scan_box=519,74,617,164 size=700x643
2026-12-02 12:20:30 UTC  CROP  P02 P02_c01.jpg scan_box=792,113,873,179 size=700x570
2026-12-02 12:20:30 UTC  CROP  P05 P05_c01.jpg scan_box=986,317,1284,413 size=700x226
2026-12-02 12:20:30 UTC  CROP  P06 P06_c01.jpg scan_box=606,388,1053,469 size=700x127
2026-12-02 12:20:30 UTC  CROP  P07 P07_c01.jpg scan_box=1171,425,1361,509 size=700x309
2026-12-02 12:20:31 UTC  CROP  P08 P08_c01.jpg scan_box=514,476,674,549 size=700x319
2026-12-02 12:20:31 UTC  CROP  P10 P10_c01.jpg scan_box=241,639,559,779 size=700x308 on=G03
2026-12-02 12:20:31 UTC  CROP  P13 P13_c01.jpg scan_box=1310,637,1616,775 size=700x316
2026-12-02 12:20:31 UTC  CROP  P14 P14_c01.jpg scan_box=1395,786,1476,870 size=675x700
2026-12-02 12:20:31 UTC  CROP  P15 P15_c01.jpg scan_box=1064,900,1304,1011 size=700x324
2026-12-02 12:20:31 UTC  CROP  P16 P16_c01.jpg scan_box=228,1039,944,1144 size=700x103
2026-12-02 12:20:32 UTC  CROP  P17 P17_c01.jpg scan_box=1031,1100,1270,1189 size=700x261
2026-12-02 12:20:32 UTC  CROP  P18 P18_c01.jpg scan_box=916,1222,994,1299 size=700x691
2026-12-02 12:20:32 UTC  CROP  P20 P20_c01.jpg scan_box=1111,1337,1192,1394 size=700x493
2026-12-02 12:20:32 UTC  CROP  P21 P21_c01.jpg scan_box=1082,1398,1299,1512 size=700x368
2026-12-02 12:20:32 UTC  CROP  P22 P22_c01.jpg scan_box=1152,1786,1382,1898 size=700x341
2026-12-02 12:20:32 UTC  CROP  P23 P23_c01.jpg scan_box=1121,1914,1590,2023 size=700x163
2026-12-02 12:20:33 UTC  CROP  P23 P23_c02.jpg scan_box=231,2041,450,2162 size=700x387
2026-12-02 12:20:33 UTC  CROP  P24 P24_c01.jpg scan_box=592,2188,1051,2358 size=700x259
2026-12-02 12:20:33 UTC  CROP  P24 P24_c02.jpg scan_box=784,2282,1187,2367 size=700x148
2026-12-02 12:22:13 UTC  READINGS  places=18 letters=35 seen_sha256=0775e43071c8438d923003b992cec4ba5aad9126bc1aab0bf1c51a9bb8bc8190
2026-12-02 12:26:04 UTC  APPLY  places=18 changed=4 page_sha256=9032fb889d3eca536a10b9de8f4edcf0938d13169933a77e953c0fec5343a107 answers_sha256=b56cfc35819cd711e1c07e1635649266ed8b405eb38486b4d00c61e3495f3d91 unknown_commands=0
2026-12-02 12:26:05 UTC  DONE  all conditions hold
2026-12-02 12:52:55 UTC  DONE  all conditions hold
```
