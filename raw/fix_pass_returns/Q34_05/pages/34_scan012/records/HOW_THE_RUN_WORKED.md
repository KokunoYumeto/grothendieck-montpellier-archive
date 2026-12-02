# How the run worked: Q34_05_34_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_05_34_012

Page: cote 34, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:21 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=31
2026-12-02 12:21:47 UTC  CROP  P01 P01_c01.jpg scan_box=616,31,953,115 size=700x174
2026-12-02 12:21:47 UTC  CROP  P06 P06_c01.jpg scan_box=1196,327,1414,410 size=700x267 on=G02
2026-12-02 12:21:47 UTC  CROP  P07 P07_c01.jpg scan_box=268,430,515,489 size=700x167
2026-12-02 12:21:48 UTC  CROP  P08 P08_c01.jpg scan_box=559,408,645,479 size=700x578
2026-12-02 12:21:48 UTC  CROP  P11 P11_c01.jpg scan_box=800,495,873,559 size=700x614
2026-12-02 12:21:48 UTC  CROP  P12 P12_c01.jpg scan_box=1263,479,1339,556 size=691x700
2026-12-02 12:21:48 UTC  CROP  P14 P14_c01.jpg scan_box=923,578,1100,645 size=700x265
2026-12-02 12:21:49 UTC  CROP  P18 P18_c01.jpg scan_box=747,744,969,831 size=700x274
2026-12-02 12:21:49 UTC  CROP  P21 P21_c01.jpg scan_box=1366,840,1588,909 size=700x218
2026-12-02 12:21:49 UTC  CROP  P22 P22_c01.jpg scan_box=187,585,577,810 size=700x404 on=G03
2026-12-02 12:21:49 UTC  CROP  P23 P23_c01.jpg scan_box=189,864,422,1048 size=700x553
2026-12-02 12:21:50 UTC  CROP  P24 P24_c01.jpg scan_box=470,855,671,1040 size=700x644
2026-12-02 12:21:50 UTC  CROP  P25 P25_c01.jpg scan_box=959,1141,1246,1230 size=700x217
2026-12-02 12:21:50 UTC  CROP  P26 P26_c01.jpg scan_box=504,1256,1276,1479 size=700x202
2026-12-02 12:21:50 UTC  CROP  P27 P27_c01.jpg scan_box=553,1500,795,1576 size=700x220
2026-12-02 12:21:50 UTC  CROP  P28 P28_c01.jpg scan_box=609,1586,1261,1764 size=700x191
2026-12-02 12:21:51 UTC  CROP  P29 P29_c01.jpg scan_box=1028,1734,1257,1808 size=700x226
2026-12-02 12:21:51 UTC  CROP  P30 P30_c01.jpg scan_box=281,1855,362,1915 size=700x519
2026-12-02 12:21:51 UTC  CROP  P31 P31_c01.jpg scan_box=636,1896,1166,1978 size=700x108
2026-12-02 12:21:51 UTC  CROP  P31 P31_c02.jpg scan_box=633,1972,1327,2083 size=700x112
2026-12-02 12:23:24 UTC  CROP  P19 P19_c01.jpg scan_box=1206,774,1360,831 size=700x259
2026-12-02 12:23:25 UTC  CROP  P25 P25_c02.jpg scan_box=1230,1138,1651,1228 size=700x150
2026-12-02 12:23:25 UTC  CROP  P26 P26_c02.jpg scan_box=655,1273,737,1348 size=700x640
2026-12-02 12:23:25 UTC  CROP  P31 P31_c03.jpg scan_box=904,1902,979,1972 size=700x653
2026-12-02 12:24:44 UTC  READINGS  places=20 letters=39 seen_sha256=3c2db5d00a9414be980a68712d869df39c4ad0b01c0dc4d8ae596b7a7f46fabd
2026-12-02 12:27:04 UTC  CROP  P26 P26_c03.jpg scan_box=674,1403,742,1472 size=690x700
2026-12-02 12:27:04 UTC  CROP  P19 P19_c02.jpg scan_box=633,1086,774,1161 size=700x372 on=G04
2026-12-02 12:27:04 UTC  CROP  P31 P31_c04.jpg scan_box=794,2016,849,2076 size=642x700
2026-12-02 12:30:02 UTC  APPLY  places=20 changed=15 page_sha256=e3cfc64858f7712375be4d3f1c49e7ab0f2f84b77354cb8643fa42a7874baffe answers_sha256=b82db8924de46eb4da9bdddb5312b0c9584d11f6fcbef0104c0ecef1542f2dd5 unknown_commands=0
2026-12-02 12:30:02 UTC  DONE  all conditions hold
2026-12-02 12:52:14 UTC  DONE  all conditions hold
```
