# How the run worked: Q64_22_64_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_22_64_061

Page: cote 64, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:45 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=9
2026-12-03 15:23:44 UTC  CROP  P01 P01_c01.jpg scan_box=781,58,1041,158 size=700x269
2026-12-03 15:23:44 UTC  CROP  P02 P02_c01.jpg scan_box=1040,546,1240,667 size=700x424
2026-12-03 15:23:45 UTC  CROP  P02 P02_c02.jpg scan_box=734,272,959,426 size=700x479
2026-12-03 15:23:45 UTC  CROP  P03 P03_c01.jpg scan_box=499,800,761,884 size=700x224
2026-12-03 15:23:46 UTC  CROP  P03 P03_c02.jpg scan_box=728,955,1257,1079 size=700x164
2026-12-03 15:23:46 UTC  CROP  P06 P06_c01.jpg scan_box=376,1266,489,1398 size=599x700
2026-12-03 15:23:46 UTC  CROP  P07 P07_c01.jpg scan_box=287,1402,505,1515 size=700x363
2026-12-03 15:23:46 UTC  CROP  P08 P08_c01.jpg scan_box=454,1615,1038,1791 size=700x211 on=page.jpg
2026-12-03 15:23:46 UTC  CROP  P08 P08_c02.jpg scan_box=1021,1615,1425,1755 size=700x243 on=page.jpg
2026-12-03 15:23:47 UTC  CROP  P08 P08_c03.jpg scan_box=1113,1730,1608,1858 size=700x181 on=page.jpg
2026-12-03 15:23:47 UTC  CROP  P08 P08_c04.jpg scan_box=646,1811,886,1948 size=700x400
2026-12-03 15:23:47 UTC  CROP  P09 P09_c01.jpg scan_box=1229,2097,1636,2237 size=700x241 on=page.jpg
2026-12-03 15:25:06 UTC  READINGS  places=7 letters=14 seen_sha256=edf8bd1280439df92e7a3374a1ed078702ee55dfa5f0e6d3feaccca314d4c497
2026-12-03 15:27:08 UTC  APPLY  places=7 changed=3 page_sha256=b0c441be888befd8ecc75ebcd8c92aaef26f73fd766b38a985721fbcd6c60059 answers_sha256=c4a5046cbe11e2d452cc275e6c6842dbf03b10fca9d191e05e9b0264340a8a6e unknown_commands=0
2026-12-03 15:27:08 UTC  DONE  all conditions hold
```
