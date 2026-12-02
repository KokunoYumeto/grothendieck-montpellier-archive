# How the run worked: Q19_15_19_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_15_19_084

Page: cote 19, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 14 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:32 UTC  PLACES  places=30 pictures=4 his=0 placed_by_map=41
2026-12-02 12:28:02 UTC  CROP  P01 P01_c01.jpg scan_box=540,93,605,164 size=641x700
2026-12-02 12:28:03 UTC  CROP  P02 P02_c01.jpg scan_box=1289,80,1517,172 size=700x282
2026-12-02 12:28:03 UTC  CROP  P03 P03_c01.jpg scan_box=1024,168,1225,248 size=700x279
2026-12-02 12:28:03 UTC  CROP  P05 P05_c01.jpg scan_box=940,254,1346,316 size=700x107
2026-12-02 12:28:03 UTC  CROP  P06 P06_c01.jpg scan_box=1468,224,1681,331 size=700x352 on=page.jpg
2026-12-02 12:28:04 UTC  CROP  P07 P07_c01.jpg scan_box=687,447,906,514 size=700x214
2026-12-02 12:28:04 UTC  CROP  P09 P09_c01.jpg scan_box=1312,504,1474,567 size=700x272
2026-12-02 12:28:04 UTC  CROP  P10 P10_c01.jpg scan_box=775,605,998,682 size=700x242
2026-12-02 12:28:04 UTC  CROP  P11 P11_c01.jpg scan_box=1043,557,1456,654 size=700x164
2026-12-02 12:28:04 UTC  CROP  P14 P14_c01.jpg scan_box=619,711,846,789 size=700x241
2026-12-02 12:28:05 UTC  CROP  P15 P15_c01.jpg scan_box=1149,662,1345,748 size=700x307
2026-12-02 12:28:05 UTC  CROP  P20 P20_c01.jpg scan_box=647,845,794,960 size=700x548
2026-12-02 12:28:05 UTC  CROP  P22 P22_c01.jpg scan_box=995,869,1180,967 size=700x371
2026-12-02 12:28:05 UTC  CROP  P23 P23_c01.jpg scan_box=599,982,795,1078 size=700x343
2026-12-02 12:28:05 UTC  CROP  P26 P26_c01.jpg scan_box=785,1075,881,1171 size=700x700
2026-12-02 12:28:06 UTC  CROP  P26 P26_c02.jpg scan_box=1126,1056,1372,1153 size=700x276
2026-12-02 12:28:06 UTC  CROP  P27 P27_c01.jpg scan_box=152,1159,475,1282 size=700x267 on=page.jpg
2026-12-02 12:28:06 UTC  CROP  P31 P31_c01.jpg scan_box=807,1437,983,1531 size=700x374
2026-12-02 12:28:06 UTC  CROP  P33 P33_c01.jpg scan_box=1211,1413,1476,1503 size=700x238
2026-12-02 12:28:06 UTC  CROP  P33 P33_c02.jpg scan_box=241,1575,745,1666 size=700x126
2026-12-02 12:28:07 UTC  CROP  P34 P34_c01.jpg scan_box=1040,1494,1405,1618 size=700x238
2026-12-02 12:28:07 UTC  CROP  P35 P35_c01.jpg scan_box=631,1642,819,1836 size=678x700 on=G04
2026-12-02 12:28:07 UTC  CROP  P35 P35_c02.jpg scan_box=1251,1628,1490,1796 size=700x492 on=G04
2026-12-02 12:28:07 UTC  CROP  P39 P39_c01.jpg scan_box=1116,1857,1469,1987 size=700x258
2026-12-02 12:28:07 UTC  CROP  P42 P42_c01.jpg scan_box=186,87,445,190 size=700x278
2026-12-02 12:29:42 UTC  CROP  P36 P36_c01.jpg scan_box=248,1807,918,1928 size=700x126
2026-12-02 12:30:51 UTC  READINGS  places=30 letters=58 seen_sha256=9e226571aa3b7c4e673c7ef8ef7699011f44e02f09ae917b3a04007b1f78207e
2026-12-02 12:33:32 UTC  CROP  P42 P42_c02.jpg scan_box=171,1163,464,1270 size=700x256
2026-12-02 12:33:32 UTC  CROP  P41 P41_c01.jpg scan_box=1219,2008,1297,2076 size=700x610
2026-12-02 12:33:32 UTC  CROP  P26 P26_c03.jpg scan_box=605,1111,714,1186 size=700x482
2026-12-02 12:33:32 UTC  CROP  P07 P07_c02.jpg scan_box=203,458,643,544 size=700x137
2026-12-02 12:33:32 UTC  CROP  P36 P36_c02.jpg scan_box=943,1809,1002,1863 size=700x641
2026-12-02 12:33:59 UTC  CROP  P41 P41_c02.jpg scan_box=1151,2007,1268,2076 size=700x413
2026-12-02 12:36:35 UTC  APPLY  places=30 changed=10 page_sha256=6d1268f32eb1f63fa05ee0102213ba8e489e99c23851dfa7dd023b1e997f0ab2 answers_sha256=0fc48f451ba0bf4511e6a31b409b318f7c1fe00f134ea6b4c509a8252393e240 unknown_commands=0
2026-12-02 12:36:35 UTC  DONE  all conditions hold
2026-12-02 13:04:31 UTC  DONE  all conditions hold
```
