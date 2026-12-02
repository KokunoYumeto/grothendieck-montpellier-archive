# How the run worked: Q31_03_31_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_03_31_067

Page: cote 31, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 7 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:32 UTC  PLACES  places=26 pictures=9 his=0 placed_by_map=27
2026-12-02 09:11:54 UTC  CROP  P01 P01_c01.jpg scan_box=253,86,576,216 size=700x282
2026-12-02 09:11:54 UTC  CROP  P02 P02_c01.jpg scan_box=633,146,701,232 size=553x700
2026-12-02 09:11:54 UTC  CROP  P03 P03_c01.jpg scan_box=1210,90,1369,183 size=700x409
2026-12-02 09:11:54 UTC  CROP  P05 P05_c01.jpg scan_box=290,237,415,312 size=700x420
2026-12-02 09:11:55 UTC  CROP  P06 P06_c01.jpg scan_box=1003,340,1250,423 size=700x235
2026-12-02 09:11:55 UTC  CROP  P07 P07_c01.jpg scan_box=618,424,759,503 size=700x392
2026-12-02 09:11:55 UTC  CROP  P08 P08_c01.jpg scan_box=752,397,874,493 size=700x551
2026-12-02 09:11:55 UTC  CROP  P10 P10_c01.jpg scan_box=1008,517,1279,614 size=700x251
2026-12-02 09:11:56 UTC  CROP  P10 P10_c02.jpg scan_box=1063,612,1522,738 size=700x192
2026-12-02 09:11:56 UTC  CROP  P11 P11_c01.jpg scan_box=1371,823,1513,896 size=700x360
2026-12-02 09:11:56 UTC  CROP  P11 P11_c02.jpg scan_box=1073,830,1242,937 size=700x443
2026-12-02 09:11:56 UTC  CROP  P12 P12_c01.jpg scan_box=745,944,1288,1003 size=700x76
2026-12-02 09:11:56 UTC  CROP  P13 P13_c01.jpg scan_box=352,1147,737,1251 size=700x189
2026-12-02 09:11:57 UTC  CROP  P14 P14_c01.jpg scan_box=366,1239,562,1305 size=700x236
2026-12-02 09:11:57 UTC  CROP  P15 P15_c01.jpg scan_box=514,1290,654,1371 size=700x405
2026-12-02 09:11:57 UTC  CROP  P16 P16_c01.jpg scan_box=1381,1275,1592,1339 size=700x212
2026-12-02 09:11:57 UTC  CROP  P17 P17_c01.jpg scan_box=636,1377,961,1464 size=700x187
2026-12-02 09:11:57 UTC  CROP  P18 P18_c01.jpg scan_box=1179,1396,1327,1482 size=700x407
2026-12-02 09:11:58 UTC  CROP  P19 P19_c01.jpg scan_box=1431,1339,1571,1407 size=700x340
2026-12-02 09:11:58 UTC  CROP  P20 P20_c01.jpg scan_box=850,1479,964,1542 size=700x387
2026-12-02 09:11:58 UTC  CROP  P21 P21_c01.jpg scan_box=479,1569,785,1644 size=700x172
2026-12-02 09:11:58 UTC  CROP  P23 P23_c01.jpg scan_box=834,1876,1597,1955 size=700x72
2026-12-02 09:11:58 UTC  CROP  P25 P25_c01.jpg scan_box=1285,2043,1383,2092 size=700x350
2026-12-02 09:11:59 UTC  CROP  P26 P26_c01.jpg scan_box=388,2096,878,2169 size=700x104
2026-12-02 09:11:59 UTC  CROP  P27 P27_c01.jpg scan_box=1298,2112,1375,2161 size=700x445
2026-12-02 09:11:59 UTC  CROP  P28 P28_c01.jpg scan_box=30,371,437,701 size=700x568 on=page.jpg
2026-12-02 09:11:59 UTC  CROP  P28 P28_c02.jpg scan_box=30,642,460,983 size=700x555 on=page.jpg
2026-12-02 09:13:53 UTC  CROP  P04 P04_c01.jpg scan_box=1303,144,1654,244 size=700x199
2026-12-02 09:13:53 UTC  CROP  P23 P23_c02.jpg scan_box=872,1707,1325,1859 size=700x235
2026-12-02 09:13:53 UTC  CROP  P28 P28_c03.jpg scan_box=96,464,417,662 size=700x432 on=page.jpg
2026-12-02 09:14:59 UTC  READINGS  places=26 letters=51 seen_sha256=5d04b445e333ed591100f3535ea7c34b7a08388db9b15f9b8698ff4b9cba6622
2026-12-02 09:19:12 UTC  APPLY  places=26 changed=6 page_sha256=cd47a478dc1abd6fd8d535cd56e7dbb0ad8465fbec38798cfa674a2799e69a72 answers_sha256=c32406ebd2862c7033e4a60e0c3286fa7857ab4ac6f5a8eaf1b4a58db28b4b13 unknown_commands=0
2026-12-02 09:19:12 UTC  DONE  all conditions hold
2026-12-02 09:49:13 UTC  DONE  all conditions hold
```
