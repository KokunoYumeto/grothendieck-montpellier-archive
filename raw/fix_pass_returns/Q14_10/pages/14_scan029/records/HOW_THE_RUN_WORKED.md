# How the run worked: Q14_10_14_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_10_14_029

Page: cote 14, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 10:15:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:43:10 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=12
2026-12-02 09:44:27 UTC  CROP  P01 P01_c01.jpg scan_box=188,76,595,170 size=700x162
2026-12-02 09:44:27 UTC  CROP  P02 P02_c01.jpg scan_box=994,392,1379,500 size=700x196
2026-12-02 09:44:27 UTC  CROP  P03 P03_c01.jpg scan_box=614,474,717,564 size=700x612 on=G02
2026-12-02 09:44:27 UTC  CROP  P04 P04_c01.jpg scan_box=231,594,315,679 size=692x700
2026-12-02 09:44:28 UTC  CROP  P05 P05_c01.jpg scan_box=1307,575,1420,675 size=700x619
2026-12-02 09:44:28 UTC  CROP  P06 P06_c01.jpg scan_box=753,696,994,808 size=700x325
2026-12-02 09:44:28 UTC  CROP  P07 P07_c01.jpg scan_box=864,1242,946,1321 size=700x674
2026-12-02 09:44:28 UTC  CROP  P08 P08_c01.jpg scan_box=230,1377,421,1465 size=700x323
2026-12-02 09:44:28 UTC  CROP  P09 P09_c01.jpg scan_box=797,1339,892,1427 size=700x648
2026-12-02 09:44:28 UTC  CROP  P10 P10_c01.jpg scan_box=234,1584,608,1685 size=700x189
2026-12-02 09:44:29 UTC  CROP  P11 P11_c01.jpg scan_box=706,1701,1052,1805 size=700x210
2026-12-02 09:44:29 UTC  CROP  P12 P12_c01.jpg scan_box=1387,1838,1502,1902 size=700x390
2026-12-02 09:44:29 UTC  CROP  P13 P13_c01.jpg scan_box=0,7,306,519 size=418x700 on=page.jpg
2026-12-02 09:45:25 UTC  READINGS  places=13 letters=25 seen_sha256=6a519c43234d37f2beb11205d785c58fed5bac1000da3fa8999d9f1745277322
2026-12-02 09:46:26 UTC  CROP  P09 P09_c02.jpg scan_box=535,1376,702,1456 size=700x335
2026-12-02 09:46:26 UTC  CROP  X01 X01_c01.jpg scan_box=184,71,494,171 size=700x226 on=G01
2026-12-02 09:46:27 UTC  CROP  X02 X02_c01.jpg scan_box=284,1262,637,1356 size=700x186 on=G04
2026-12-02 09:47:51 UTC  APPLY  places=13 changed=12 page_sha256=fc900864f6f3bfb00e7784b1d457457c1c6a5f5ef711f7023e9c26fd7e50dd83 answers_sha256=33e90bc3c467e7ff107a56cfb9bff74c22c0d8dce808ccd288816d1a836ed724 unknown_commands=0
2026-12-02 09:47:51 UTC  DONE  all conditions hold
2026-12-02 10:15:23 UTC  DONE  all conditions hold
```
