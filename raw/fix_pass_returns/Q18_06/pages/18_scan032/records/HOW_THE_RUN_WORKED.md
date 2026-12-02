# How the run worked: Q18_06_18_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_06_18_032

Page: cote 18, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 14 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 28 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:54:06 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=33
2026-12-02 11:56:10 UTC  CROP  P01 P01_c01.jpg scan_box=696,68,1232,232 size=700x214 on=page.jpg
2026-12-02 11:56:11 UTC  CROP  P01 P01_c02.jpg scan_box=1213,68,1666,240 size=700x266 on=page.jpg
2026-12-02 11:56:11 UTC  CROP  P02 P02_c01.jpg scan_box=785,432,986,514 size=700x286
2026-12-02 11:56:11 UTC  CROP  P03 P03_c01.jpg scan_box=992,518,1289,600 size=700x193
2026-12-02 11:56:11 UTC  CROP  P04 P04_c01.jpg scan_box=836,638,1038,761 size=700x426
2026-12-02 11:56:12 UTC  CROP  P05 P05_c01.jpg scan_box=1192,628,1267,705 size=682x700
2026-12-02 11:56:12 UTC  CROP  P06 P06_c01.jpg scan_box=1344,726,1452,812 size=700x557
2026-12-02 11:56:12 UTC  CROP  P07 P07_c01.jpg scan_box=1469,721,1651,809 size=700x338
2026-12-02 11:56:12 UTC  CROP  P08 P08_c01.jpg scan_box=914,827,1144,909 size=700x250
2026-12-02 11:56:13 UTC  CROP  P09 P09_c01.jpg scan_box=381,912,892,1008 size=700x132
2026-12-02 11:56:13 UTC  CROP  P10 P10_c01.jpg scan_box=950,918,1249,999 size=700x190
2026-12-02 11:56:13 UTC  CROP  P11 P11_c01.jpg scan_box=924,1011,1087,1095 size=700x361
2026-12-02 11:56:13 UTC  CROP  P12 P12_c01.jpg scan_box=1096,1017,1189,1089 size=700x542
2026-12-02 11:56:13 UTC  CROP  P13 P13_c01.jpg scan_box=1186,1021,1430,1096 size=700x215
2026-12-02 11:56:14 UTC  CROP  P15 P15_c01.jpg scan_box=892,1090,1116,1167 size=700x241
2026-12-02 11:56:14 UTC  CROP  P16 P16_c01.jpg scan_box=612,1185,688,1250 size=700x599
2026-12-02 11:56:14 UTC  CROP  P17 P17_c01.jpg scan_box=804,1181,917,1257 size=700x471
2026-12-02 11:57:14 UTC  CROP  P18 P18_c01.jpg scan_box=477,1264,976,1355 size=700x128
2026-12-02 11:57:14 UTC  CROP  P18 P18_c02.jpg scan_box=1246,1260,1552,1350 size=700x206
2026-12-02 11:57:14 UTC  CROP  P19 P19_c01.jpg scan_box=463,1341,753,1428 size=700x210
2026-12-02 11:57:14 UTC  CROP  P20 P20_c01.jpg scan_box=650,1373,852,1450 size=700x267
2026-12-02 11:57:14 UTC  CROP  P21 P21_c01.jpg scan_box=599,1455,786,1544 size=700x333
2026-12-02 11:57:14 UTC  CROP  P23 P23_c01.jpg scan_box=251,1545,356,1617 size=700x480
2026-12-02 11:57:15 UTC  CROP  P24 P24_c01.jpg scan_box=370,1536,685,1626 size=700x200
2026-12-02 11:57:15 UTC  CROP  P25 P25_c01.jpg scan_box=956,1606,1256,1714 size=700x252
2026-12-02 11:57:15 UTC  CROP  P26 P26_c01.jpg scan_box=844,1702,999,1795 size=700x420
2026-12-02 11:57:15 UTC  CROP  P27 P27_c01.jpg scan_box=1310,1706,1548,1783 size=700x226
2026-12-02 11:57:15 UTC  CROP  P28 P28_c01.jpg scan_box=838,1787,1132,1880 size=700x221
2026-12-02 11:57:16 UTC  CROP  P29 P29_c01.jpg scan_box=552,1880,677,1964 size=700x470
2026-12-02 11:57:16 UTC  CROP  P30 P30_c01.jpg scan_box=801,1880,1026,1960 size=700x249
2026-12-02 11:57:16 UTC  CROP  P31 P31_c01.jpg scan_box=1421,1889,1547,1964 size=700x417
2026-12-02 11:57:16 UTC  CROP  P32 P32_c01.jpg scan_box=413,2043,663,2121 size=700x218
2026-12-02 11:57:16 UTC  CROP  P33 P33_c01.jpg scan_box=1261,2035,1366,2121 size=700x573
2026-12-02 11:58:29 UTC  CROP  P32 P32_c02.jpg scan_box=413,2055,484,2100 size=700x444
2026-12-02 11:59:20 UTC  READINGS  places=31 letters=60 seen_sha256=6e4a3420140d8f5d5e21fa8b22861f001c86054439a059a84f7c16f9f14b749b
2026-12-02 11:59:43 UTC  CROP  X01 X01_c01.jpg scan_box=264,1886,668,1967 size=700x140 on=G05
2026-12-02 12:02:57 UTC  APPLY  places=31 changed=11 page_sha256=e277b737ade4dda69b50f1a3a0f2f16f2a8c5e8c076768b80554536bb5b66114 answers_sha256=dbf22ecbe1faf155ed7b5807a20750ba394021da1598e4e34c88ec8691548d24 unknown_commands=0
2026-12-02 12:02:57 UTC  DONE  all conditions hold
2026-12-02 12:04:51 UTC  DONE  all conditions hold
```
