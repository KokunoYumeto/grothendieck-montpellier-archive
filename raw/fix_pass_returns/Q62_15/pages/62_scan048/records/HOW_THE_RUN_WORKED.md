# How the run worked: Q62_15_62_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_15_62_048

Page: cote 62, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:03 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=29
2026-12-02 12:52:40 UTC  CROP  P01 P01_c01.jpg scan_box=405,33,1069,128 size=700x100
2026-12-02 12:52:41 UTC  CROP  P02 P02_c01.jpg scan_box=595,147,733,219 size=700x365
2026-12-02 12:52:42 UTC  CROP  P04 P04_c01.jpg scan_box=1083,257,1535,387 size=700x201
2026-12-02 12:52:43 UTC  CROP  P04 P04_c02.jpg scan_box=1115,266,1333,314 size=700x154
2026-12-02 12:52:43 UTC  CROP  P05 P05_c01.jpg scan_box=197,420,361,510 size=700x384
2026-12-02 12:52:44 UTC  CROP  P08 P08_c01.jpg scan_box=998,497,1405,620 size=700x212
2026-12-02 12:52:44 UTC  CROP  P09 P09_c01.jpg scan_box=1425,503,1542,572 size=700x413
2026-12-02 12:52:45 UTC  CROP  P10 P10_c01.jpg scan_box=1375,631,1608,710 size=700x237
2026-12-02 12:52:46 UTC  CROP  P11 P11_c01.jpg scan_box=235,775,538,871 size=700x222
2026-12-02 12:52:46 UTC  CROP  P12 P12_c01.jpg scan_box=632,778,897,873 size=700x251
2026-12-02 12:52:47 UTC  CROP  P16 P16_c01.jpg scan_box=241,1159,469,1255 size=700x295
2026-12-02 12:52:48 UTC  CROP  P18 P18_c01.jpg scan_box=1249,1131,1333,1211 size=700x667
2026-12-02 12:52:48 UTC  CROP  P19 P19_c01.jpg scan_box=522,1255,712,1360 size=700x387
2026-12-02 12:52:49 UTC  CROP  P21 P21_c01.jpg scan_box=1061,1246,1175,1338 size=700x565
2026-12-02 12:52:49 UTC  CROP  P23 P23_c01.jpg scan_box=1340,1310,1645,1414 size=700x239
2026-12-02 12:52:50 UTC  CROP  P24 P24_c01.jpg scan_box=986,1393,1501,1491 size=700x133
2026-12-02 12:52:50 UTC  CROP  P24 P24_c02.jpg scan_box=1251,1404,1464,1478 size=700x243
2026-12-02 12:52:51 UTC  CROP  P27 P27_c01.jpg scan_box=805,1773,1191,1864 size=700x165
2026-12-02 12:52:51 UTC  CROP  P27 P27_c02.jpg scan_box=929,1843,1281,1911 size=700x135
2026-12-02 12:52:52 UTC  CROP  P27 P27_c03.jpg scan_box=989,1900,1156,1967 size=700x281
2026-12-02 12:52:53 UTC  CROP  P28 P28_c01.jpg scan_box=1395,1908,1554,1984 size=700x335
2026-12-02 12:52:53 UTC  CROP  P29 P29_c01.jpg scan_box=405,2007,529,2084 size=700x435
2026-12-02 12:55:01 UTC  READINGS  places=20 letters=40 seen_sha256=45e3bfa5710c57989c317b25dddf7ad2c0355c610b6bda9b0a2e2046e5e6a013
2026-12-02 12:56:54 UTC  CROP  P11 P11_c02.jpg scan_box=1509,720,1589,793 size=700x639 on=G02
2026-12-02 13:00:32 UTC  APPLY  places=20 changed=9 page_sha256=8b022a379bdd964655bac6616f69f4bc5937e54ae5d0edc076dab3e43370022c answers_sha256=8fbe6b45a1c6f3d9e0fc5cdf2fab12d2c564b4caf58a7c317a4c5b788d7be0e8 unknown_commands=0
2026-12-02 13:00:32 UTC  DONE  all conditions hold
2026-12-02 13:03:40 UTC  DONE  all conditions hold
```
