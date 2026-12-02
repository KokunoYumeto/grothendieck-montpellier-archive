# How the run worked: Q122_03_122_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_03_122_026

Page: cote 122, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:25:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:41 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=27
2026-12-02 11:43:29 UTC  CROP  P01 P01_c01.jpg scan_box=1047,62,1320,127 size=700x167
2026-12-02 11:43:29 UTC  CROP  P03 P03_c01.jpg scan_box=462,276,569,339 size=700x412
2026-12-02 11:43:30 UTC  CROP  P03 P03_c02.jpg scan_box=835,262,992,337 size=700x334
2026-12-02 11:43:30 UTC  CROP  P04 P04_c01.jpg scan_box=1004,365,1124,547 size=462x700
2026-12-02 11:43:30 UTC  CROP  P04 P04_c02.jpg scan_box=1344,379,1460,544 size=492x700
2026-12-02 11:43:30 UTC  CROP  P04 P04_c03.jpg scan_box=616,385,812,466 size=700x289
2026-12-02 11:43:30 UTC  CROP  P06 P06_c01.jpg scan_box=1024,586,1108,671 size=692x700
2026-12-02 11:43:31 UTC  CROP  P07 P07_c01.jpg scan_box=1171,587,1245,667 size=648x700
2026-12-02 11:43:31 UTC  CROP  P09 P09_c01.jpg scan_box=988,903,1075,981 size=700x628
2026-12-02 11:43:31 UTC  CROP  P11 P11_c01.jpg scan_box=943,1089,1250,1174 size=700x194
2026-12-02 11:43:31 UTC  CROP  P12 P12_c01.jpg scan_box=358,1235,583,1329 size=700x292
2026-12-02 11:43:31 UTC  CROP  P13 P13_c01.jpg scan_box=369,1336,549,1403 size=700x261
2026-12-02 11:43:32 UTC  CROP  P14 P14_c01.jpg scan_box=965,1291,1170,1356 size=700x222
2026-12-02 11:43:32 UTC  CROP  P15 P15_c01.jpg scan_box=1404,1283,1662,1352 size=700x187
2026-12-02 11:43:32 UTC  CROP  P16 P16_c01.jpg scan_box=833,1371,1254,1462 size=700x151
2026-12-02 11:43:32 UTC  CROP  P17 P17_c01.jpg scan_box=671,1499,758,1560 size=700x491
2026-12-02 11:43:32 UTC  CROP  P18 P18_c01.jpg scan_box=1055,1472,1130,1540 size=700x635
2026-12-02 11:43:33 UTC  CROP  P19 P19_c01.jpg scan_box=782,1565,855,1640 size=681x700
2026-12-02 11:43:33 UTC  CROP  P20 P20_c01.jpg scan_box=851,1728,1081,1793 size=700x198
2026-12-02 11:43:33 UTC  CROP  P21 P21_c01.jpg scan_box=1163,1645,1492,1766 size=700x257
2026-12-02 11:43:33 UTC  CROP  P22 P22_c01.jpg scan_box=372,1835,671,1908 size=700x171
2026-12-02 11:43:33 UTC  CROP  P23 P23_c01.jpg scan_box=882,1792,1033,1850 size=700x269
2026-12-02 11:43:34 UTC  CROP  P25 P25_c01.jpg scan_box=740,1967,1029,2033 size=700x160 on=G06
2026-12-02 11:43:34 UTC  CROP  P25 P25_c02.jpg scan_box=1196,1924,1664,2000 size=700x114 on=G06
2026-12-02 11:43:34 UTC  CROP  P27 P27_c01.jpg scan_box=1043,2045,1557,2115 size=700x95
2026-12-02 11:43:34 UTC  CROP  P28 P28_c01.jpg scan_box=100,1770,264,1898 size=700x546 on=G05
2026-12-02 11:45:32 UTC  READINGS  places=23 letters=42 seen_sha256=d2aa7fdd725d49cad0128901e5106f92bd3ed8a92769b7792d5a588753e42a03
2026-12-02 11:46:55 UTC  CROP  P11 P11_c02.jpg scan_box=1300,1087,1442,1158 size=700x350
2026-12-02 11:46:55 UTC  CROP  P17 P17_c02.jpg scan_box=548,1494,759,1566 size=700x239
2026-12-02 11:49:31 UTC  APPLY  places=23 changed=12 page_sha256=a175c286807d33ced5991e5d07571ca4865648021d029abe65b9ccfd27b22354 answers_sha256=09af6892914dca4737d6e2f008b192ecfcf933bfd1bf4a45f982228fef270876 unknown_commands=0
2026-12-02 11:49:32 UTC  DONE  all conditions hold
2026-12-02 12:24:25 UTC  APPLY  places=23 changed=12 page_sha256=a175c286807d33ced5991e5d07571ca4865648021d029abe65b9ccfd27b22354 answers_sha256=86299d913e5a42307e19433ef9f2174d849b52dcdd788a6d70055481c28a4817 unknown_commands=0
2026-12-02 12:24:25 UTC  DONE  all conditions hold
2026-12-02 12:25:24 UTC  DONE  all conditions hold
```
