# How the run worked: Q87_05_87_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_05_87_028

Page: cote 87, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 20 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:12 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=33
2026-12-02 08:54:50 UTC  CROP  P01 P01_c01.jpg scan_box=382,166,606,241 size=700x234
2026-12-02 08:54:50 UTC  CROP  P02 P02_c01.jpg scan_box=1278,183,1654,349 size=700x309
2026-12-02 08:54:50 UTC  CROP  P02 P02_c02.jpg scan_box=963,294,1653,401 size=700x109
2026-12-02 08:54:50 UTC  CROP  P03 P03_c01.jpg scan_box=952,351,1281,484 size=700x283
2026-12-02 08:54:50 UTC  CROP  P04 P04_c01.jpg scan_box=1269,376,1436,478 size=700x428
2026-12-02 08:54:51 UTC  CROP  P05 P05_c01.jpg scan_box=1405,415,1490,479 size=700x527
2026-12-02 08:54:51 UTC  CROP  P08 P08_c01.jpg scan_box=233,572,382,656 size=700x395
2026-12-02 08:54:51 UTC  CROP  P09 P09_c01.jpg scan_box=304,562,456,644 size=700x378
2026-12-02 08:54:51 UTC  CROP  P12 P12_c01.jpg scan_box=958,559,1034,614 size=700x507
2026-12-02 08:54:51 UTC  CROP  P13 P13_c01.jpg scan_box=1348,562,1457,622 size=700x385
2026-12-02 08:54:51 UTC  CROP  P14 P14_c01.jpg scan_box=1086,774,1297,881 size=700x355
2026-12-02 08:54:51 UTC  CROP  P15 P15_c01.jpg scan_box=1359,818,1419,888 size=600x700
2026-12-02 08:54:52 UTC  CROP  P16 P16_c01.jpg scan_box=537,1000,770,1078 size=700x234
2026-12-02 08:54:52 UTC  CROP  P17 P17_c01.jpg scan_box=902,1074,1663,1131 size=700x52
2026-12-02 08:54:52 UTC  CROP  P18 P18_c01.jpg scan_box=1024,1115,1285,1175 size=700x161
2026-12-02 08:54:52 UTC  CROP  P19 P19_c01.jpg scan_box=694,1130,893,1205 size=700x264
2026-12-02 08:54:52 UTC  CROP  P20 P20_c01.jpg scan_box=1115,1133,1365,1209 size=700x213
2026-12-02 08:54:52 UTC  CROP  P21 P21_c01.jpg scan_box=993,1216,1137,1291 size=700x365
2026-12-02 08:54:53 UTC  CROP  P22 P22_c01.jpg scan_box=647,1393,761,1481 size=700x540
2026-12-02 08:54:53 UTC  CROP  P23 P23_c01.jpg scan_box=163,1318,603,1510 size=700x305 on=page.jpg
2026-12-02 08:54:53 UTC  CROP  P28 P28_c01.jpg scan_box=322,1806,449,1897 size=700x502
2026-12-02 08:54:53 UTC  CROP  P29 P29_c01.jpg scan_box=794,1802,1172,1896 size=700x174
2026-12-02 08:54:53 UTC  CROP  P31 P31_c01.jpg scan_box=671,1956,769,2031 size=700x536
2026-12-02 08:54:53 UTC  CROP  P32 P32_c01.jpg scan_box=747,1979,1039,2037 size=700x139
2026-12-02 08:54:54 UTC  CROP  P33 P33_c01.jpg scan_box=1382,1971,1648,2041 size=700x184
2026-12-02 08:54:54 UTC  CROP  P34 P34_c01.jpg scan_box=1596,1971,1670,2037 size=700x624
2026-12-02 08:54:54 UTC  CROP  P36 P36_c01.jpg scan_box=491,2048,1069,2180 size=700x160
2026-12-02 08:54:54 UTC  CROP  P38 P38_c01.jpg scan_box=613,2204,814,2290 size=700x300
2026-12-02 08:54:54 UTC  CROP  P42 P42_c01.jpg scan_box=27,2048,259,2307 size=627x700 on=page.jpg
2026-12-02 08:54:54 UTC  CROP  P43 P43_c01.jpg scan_box=107,2143,463,2351 size=700x409 on=page.jpg
2026-12-02 08:56:39 UTC  CROP  P24 P24_c01.jpg scan_box=287,1322,367,1387 size=700x569 on=page.jpg
2026-12-02 08:56:39 UTC  CROP  P25 P25_c01.jpg scan_box=396,1321,453,1379 size=688x700 on=G04
2026-12-02 08:56:39 UTC  CROP  P26 P26_c01.jpg scan_box=501,1415,548,1460 size=700x670 on=G04
2026-12-02 08:56:40 UTC  CROP  P27 P27_c01.jpg scan_box=531,1440,592,1489 size=700x562 on=G04
2026-12-02 08:56:40 UTC  CROP  P34 P34_c02.jpg scan_box=431,1998,573,2041 size=700x212 on=G05
2026-12-02 08:56:40 UTC  CROP  P42 P42_c02.jpg scan_box=3,2076,529,2355 size=700x371 on=G05
2026-12-02 08:58:35 UTC  READINGS  places=33 letters=66 seen_sha256=e6ea42d64f993b7bf10f679e66d6a919b20105226b4078a410b55475f3562896
2026-12-02 09:01:43 UTC  CROP  P37 P37_c01.jpg scan_box=839,2135,1336,2201 size=700x93
2026-12-02 09:03:58 UTC  APPLY  places=33 changed=11 page_sha256=7ff4fb01922cc487ae183d05a36f4281b5de863f6a54b4e02de3efe110ad81b4 answers_sha256=6e790e7bf6da5b19344d950da4c92b16ba5050a2f3127d756cda67d2428bddb4 unknown_commands=0
2026-12-02 09:03:58 UTC  DONE  all conditions hold
2026-12-02 09:21:00 UTC  DONE  all conditions hold
2026-12-02 09:24:30 UTC  APPLY  places=33 changed=11 page_sha256=e82e68a350db53cfa7e468f8f261bc5aba1d814a2ce1c7d20b4ea6e703278e3a answers_sha256=a13662267d1458014e9341beb6ed2df295f968ffff47db243fe2c30a345cfb99 unknown_commands=0
2026-12-02 09:24:30 UTC  DONE  all conditions hold
```
