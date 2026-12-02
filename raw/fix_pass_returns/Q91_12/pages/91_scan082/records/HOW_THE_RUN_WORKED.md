# How the run worked: Q91_12_91_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_12_91_082

Page: cote 91, scan 82. Written by tools/done.py from out/progress.log, 2026-12-02 13:13:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:48:58 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=29
2026-12-02 12:50:08 UTC  CROP  P01 P01_c01.jpg scan_box=832,30,1098,147 size=700x308
2026-12-02 12:50:08 UTC  CROP  P02 P02_c01.jpg scan_box=1091,84,1654,167 size=700x103
2026-12-02 12:50:09 UTC  CROP  P04 P04_c01.jpg scan_box=204,200,454,300 size=700x280
2026-12-02 12:50:09 UTC  CROP  P04 P04_c02.jpg scan_box=1263,209,1668,287 size=700x135
2026-12-02 12:50:09 UTC  CROP  P05 P05_c01.jpg scan_box=644,272,1036,342 size=700x125
2026-12-02 12:50:09 UTC  CROP  P07 P07_c01.jpg scan_box=1174,274,1342,331 size=700x238
2026-12-02 12:50:09 UTC  CROP  P08 P08_c01.jpg scan_box=840,345,1050,407 size=700x207
2026-12-02 12:50:09 UTC  CROP  P09 P09_c01.jpg scan_box=1222,350,1578,409 size=700x116
2026-12-02 12:50:10 UTC  CROP  P16 P16_c01.jpg scan_box=1176,687,1645,764 size=700x115
2026-12-02 12:50:10 UTC  CROP  P18 P18_c01.jpg scan_box=994,757,1329,825 size=700x142
2026-12-02 12:50:10 UTC  CROP  P19 P19_c01.jpg scan_box=1324,754,1533,809 size=700x184
2026-12-02 12:50:10 UTC  CROP  P21 P21_c01.jpg scan_box=1067,868,1639,981 size=700x138
2026-12-02 12:50:10 UTC  CROP  P22 P22_c01.jpg scan_box=349,1127,601,1210 size=700x231
2026-12-02 12:50:11 UTC  CROP  P23 P23_c01.jpg scan_box=988,1256,1100,1310 size=700x338
2026-12-02 12:50:11 UTC  CROP  P24 P24_c01.jpg scan_box=1533,1246,1656,1307 size=700x347
2026-12-02 12:50:11 UTC  CROP  P25 P25_c01.jpg scan_box=1358,1297,1603,1359 size=700x177
2026-12-02 12:50:11 UTC  CROP  P26 P26_c01.jpg scan_box=336,1385,570,1432 size=700x141
2026-12-02 12:50:11 UTC  CROP  P27 P27_c01.jpg scan_box=568,1387,732,1433 size=700x196
2026-12-02 12:50:12 UTC  CROP  P28 P28_c01.jpg scan_box=622,1392,1086,1442 size=700x75
2026-12-02 12:50:12 UTC  CROP  P29 P29_c01.jpg scan_box=1117,1391,1320,1439 size=700x166
2026-12-02 12:51:21 UTC  CROP  X01 X01_c01.jpg scan_box=1295,817,1601,887 size=700x160 on=G04
2026-12-02 12:51:21 UTC  CROP  P28 P28_c02.jpg scan_box=1310,1385,1620,1441 size=700x126
2026-12-02 12:52:16 UTC  READINGS  places=19 letters=38 seen_sha256=2b396b11aa0e817a1cb96505b597b27e970311c728de263f85c25d05d58a7f57
2026-12-02 12:55:58 UTC  CROP  X02 X02_c01.jpg scan_box=1068,92,1181,137 size=700x279 on=G01
2026-12-02 12:55:58 UTC  CROP  X03 X03_c01.jpg scan_box=1594,1300,1664,1356 size=700x560 on=G05
2026-12-02 12:58:51 UTC  APPLY-STOPPED  out/extra.tsv, row 3: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 13:00:02 UTC  APPLY  places=19 changed=15 page_sha256=b93153e5ac301a291f1dbf55570c15289c2c8f213024518829e4a201f894f575 answers_sha256=971f5e30759cfaaaaff10b883dd66506cc86ccdf108151c616c661d990f222ca unknown_commands=0
2026-12-02 13:00:03 UTC  DONE  all conditions hold
2026-12-02 13:13:05 UTC  DONE  all conditions hold
```
