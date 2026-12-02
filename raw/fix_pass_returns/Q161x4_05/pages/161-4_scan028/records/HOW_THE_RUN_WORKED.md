# How the run worked: Q161x4_05_161-4_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_05_161-4_028

Page: cote 161-4, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:33 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=35
2026-12-02 09:27:35 UTC  CROP  P01 P01_c01.jpg scan_box=1390,66,1709,184 size=700x259
2026-12-02 09:27:35 UTC  CROP  P02 P02_c01.jpg scan_box=334,359,450,474 size=700x694
2026-12-02 09:27:35 UTC  CROP  P06 P06_c01.jpg scan_box=1256,475,1360,542 size=700x451
2026-12-02 09:27:35 UTC  CROP  P10 P10_c01.jpg scan_box=627,804,957,917 size=700x240
2026-12-02 09:27:35 UTC  CROP  P10 P10_c02.jpg scan_box=964,813,1297,938 size=700x263
2026-12-02 09:27:35 UTC  CROP  P13 P13_c01.jpg scan_box=266,1164,370,1236 size=700x485
2026-12-02 09:27:36 UTC  CROP  P14 P14_c01.jpg scan_box=384,1165,450,1233 size=679x700
2026-12-02 09:27:36 UTC  CROP  P17 P17_c01.jpg scan_box=499,1361,570,1424 size=700x621
2026-12-02 09:27:36 UTC  CROP  P19 P19_c01.jpg scan_box=337,1444,401,1499 size=700x602
2026-12-02 09:27:36 UTC  CROP  P22 P22_c01.jpg scan_box=433,1692,681,1779 size=700x246
2026-12-02 09:27:36 UTC  CROP  P23 P23_c01.jpg scan_box=1062,1672,1484,1786 size=700x189
2026-12-02 09:27:36 UTC  CROP  P25 P25_c01.jpg scan_box=1439,1756,1504,1815 size=700x635
2026-12-02 09:27:36 UTC  CROP  P26 P26_c01.jpg scan_box=436,1829,930,1927 size=700x139 on=G05
2026-12-02 09:27:37 UTC  CROP  P26 P26_c02.jpg scan_box=1046,1827,1510,1925 size=700x148 on=G05
2026-12-02 09:27:37 UTC  CROP  P27 P27_c01.jpg scan_box=403,1943,816,2007 size=700x108
2026-12-02 09:27:37 UTC  CROP  P28 P28_c01.jpg scan_box=765,1908,1250,1970 size=700x89
2026-12-02 09:27:37 UTC  CROP  P30 P30_c01.jpg scan_box=1533,2003,1617,2060 size=700x475
2026-12-02 09:27:37 UTC  CROP  P32 P32_c01.jpg scan_box=498,2059,678,2144 size=700x331
2026-12-02 09:27:37 UTC  CROP  P33 P33_c01.jpg scan_box=728,2129,1197,2201 size=700x107
2026-12-02 09:27:38 UTC  CROP  P34 P34_c01.jpg scan_box=1203,2133,1292,2201 size=700x535
2026-12-02 09:27:38 UTC  CROP  P35 P35_c01.jpg scan_box=1336,2139,1561,2204 size=700x202
2026-12-02 09:27:38 UTC  CROP  P36 P36_c01.jpg scan_box=26,1072,376,1332 size=700x520 on=G03
2026-12-02 09:28:12 UTC  CROP  P28 P28_c02.jpg scan_box=1242,1902,1503,1959 size=700x153
2026-12-02 09:29:21 UTC  READINGS  places=20 letters=39 seen_sha256=bcca7f89de2ac1fddf1feda918839a048485076f496cbb2188b30f2bf4a1bfcb
2026-12-02 09:32:02 UTC  APPLY  places=20 changed=6 page_sha256=9f9244e38c9f6e6b1b14e58a846f2f10a37a8ef4cb957bdc0d504777b45c3c64 answers_sha256=625b9d1a59d246598a322a59b5f57996f89c2ed182de9c81548ea832085a25bb unknown_commands=0
2026-12-02 09:32:02 UTC  DONE  all conditions hold
2026-12-02 09:48:24 UTC  APPLY  places=20 changed=6 page_sha256=9f9244e38c9f6e6b1b14e58a846f2f10a37a8ef4cb957bdc0d504777b45c3c64 answers_sha256=1c3ce1cc09b14930f2a3512fd37f7a08160f3f254bfeb6d1f0a19e91ebb69fe5 unknown_commands=0
2026-12-02 09:48:24 UTC  DONE  all conditions hold
2026-12-02 09:51:08 UTC  DONE  all conditions hold
```
