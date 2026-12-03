# How the run worked: Q57_21_57_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_21_57_108

Page: cote 57, scan 108. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: P24 (none (G04 x0.77)).

## The log

```
2026-12-03 15:20:25 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=28
2026-12-03 15:21:28 UTC  CROP  P03 P03_c01.jpg scan_box=1069,190,1568,324 size=700x188
2026-12-03 15:21:28 UTC  CROP  P03 P03_c02.jpg scan_box=822,410,1226,489 size=700x137
2026-12-03 15:21:28 UTC  CROP  P03 P03_c03.jpg scan_box=1225,403,1663,531 size=700x205
2026-12-03 15:21:29 UTC  CROP  P04 P04_c01.jpg scan_box=1166,470,1273,545 size=700x491
2026-12-03 15:21:29 UTC  CROP  P05 P05_c01.jpg scan_box=1613,517,1665,592 size=485x700
2026-12-03 15:21:29 UTC  CROP  P07 P07_c01.jpg scan_box=1070,594,1633,694 size=700x124
2026-12-03 15:21:29 UTC  CROP  P09 P09_c01.jpg scan_box=756,705,987,767 size=700x188
2026-12-03 15:21:30 UTC  CROP  P10 P10_c01.jpg scan_box=770,822,1166,938 size=700x205
2026-12-03 15:21:30 UTC  CROP  P11 P11_c01.jpg scan_box=1185,667,1668,744 size=700x112
2026-12-03 15:21:30 UTC  CROP  P14 P14_c01.jpg scan_box=1278,1096,1392,1181 size=700x522
2026-12-03 15:21:30 UTC  CROP  P16 P16_c01.jpg scan_box=430,1212,1083,1313 size=700x108
2026-12-03 15:21:31 UTC  CROP  P18 P18_c01.jpg scan_box=1332,1207,1452,1295 size=700x513
2026-12-03 15:21:31 UTC  CROP  P20 P20_c01.jpg scan_box=980,1310,1255,1419 size=700x277
2026-12-03 15:21:32 UTC  CROP  P21 P21_c01.jpg scan_box=1270,1326,1415,1415 size=700x430
2026-12-03 15:21:32 UTC  CROP  P26 P26_c01.jpg scan_box=657,1842,1207,1969 size=700x162
2026-12-03 15:21:32 UTC  CROP  P26 P26_c02.jpg scan_box=1174,1848,1298,2010 size=536x700
2026-12-03 15:21:33 UTC  CROP  P27 P27_c01.jpg scan_box=1024,1942,1668,2067 size=700x136
2026-12-03 15:21:33 UTC  CROP  P28 P28_c01.jpg scan_box=1127,2047,1647,2139 size=700x124
2026-12-03 15:21:33 UTC  CROP  P29 P29_c01.jpg scan_box=15,1117,408,1495 size=700x673 on=page.jpg
2026-12-03 15:21:33 UTC  CROP  P29 P29_c02.jpg scan_box=15,1369,450,1739 size=700x595 on=page.jpg
2026-12-03 15:21:34 UTC  CROP  P32 P32_c01.jpg scan_box=83,1933,362,2136 size=700x509 on=page.jpg
2026-12-03 15:22:52 UTC  CROP  P05 P05_c02.jpg scan_box=1308,470,1489,527 size=700x220
2026-12-03 15:22:52 UTC  CROP  P29 P29_c03.jpg scan_box=255,938,541,1323 size=520x700 on=page.jpg
2026-12-03 15:24:39 UTC  READINGS  places=19 letters=38 seen_sha256=5ba64681eef77bf561632be23122c4205851712c3437a9ccfd0245f2c0e9b135
2026-12-03 15:25:56 UTC  CROP  P27 P27_c02.jpg scan_box=1578,1863,1669,1946 size=700x638
2026-12-03 15:28:12 UTC  CROP  X01 X01_c01.jpg scan_box=961,592,1521,690 size=700x122 on=G02
2026-12-03 15:29:36 UTC  APPLY  places=19 changed=8 page_sha256=3ae634d0de75191f13e1d955656022ae2e89ef8784acc690b511f932a69e5a49 answers_sha256=6bfb4f2a986f235054cf85e0de0567b2f3e76647a240a18ac87c9978a5fb32f7 unknown_commands=0
2026-12-03 15:29:36 UTC  DONE  all conditions hold
```
