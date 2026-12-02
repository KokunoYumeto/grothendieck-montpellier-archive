# How the run worked: Q23_03_23_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_03_23_028

Page: cote 23, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:09:48 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=8
2026-12-02 12:11:29 UTC  CROP  P01 P01_c01.jpg scan_box=913,89,988,167 size=673x700
2026-12-02 12:11:29 UTC  CROP  P03 P03_c01.jpg scan_box=987,200,1106,254 size=700x318
2026-12-02 12:11:30 UTC  CROP  P04 P04_c01.jpg scan_box=17,269,180,366 size=700x417
2026-12-02 12:11:30 UTC  CROP  P04 P04_c02.jpg scan_box=787,726,1009,877 size=700x476
2026-12-02 12:11:30 UTC  CROP  P04 P04_c03.jpg scan_box=842,897,1058,1103 size=700x668 on=G03
2026-12-02 12:11:30 UTC  CROP  P05 P05_c01.jpg scan_box=687,1127,1000,1338 size=700x472 on=page.jpg
2026-12-02 12:11:31 UTC  CROP  P06 P06_c01.jpg scan_box=81,1664,247,1845 size=642x700 on=G04
2026-12-02 12:11:31 UTC  CROP  P07 P07_c01.jpg scan_box=901,1562,1152,1868 size=574x700
2026-12-02 12:11:31 UTC  CROP  P09 P09_c01.jpg scan_box=885,1930,1440,2160 size=700x290 on=page.jpg
2026-12-02 12:12:14 UTC  CROP  P05 P05_c02.jpg scan_box=454,1231,676,1350 size=700x375 on=page.jpg
2026-12-02 12:12:14 UTC  CROP  P09 P09_c02.jpg scan_box=958,1934,1069,2053 size=653x700 on=page.jpg
2026-12-02 12:13:01 UTC  READINGS  places=9 letters=18 seen_sha256=cb6f2112e43a3dec48369eb54c2587baa24d57091bf4bea6d23586b4d9e5afc4
2026-12-02 12:13:41 UTC  CROP  P01 P01_c02.jpg scan_box=973,100,1104,176 size=700x406
2026-12-02 12:15:38 UTC  APPLY  places=9 changed=6 page_sha256=5b88eddebeda266e5e1e65fd8eaea5ad32809749222d14c4f1efe658d1b9a7d4 answers_sha256=e4a6aaede3597e10fe24918cd2f307c2df980ecc9221b357927fba0fc2488a10 unknown_commands=0
2026-12-02 12:15:38 UTC  DONE  all conditions hold
2026-12-02 12:42:46 UTC  APPLY  places=9 changed=7 page_sha256=376c7f3068f01f495760d22d7756bb282b24a84c599c85978c46672699cf43f8 answers_sha256=0e7d883f4b66224d2ff089a821b9eead352b0bfd4e29b2083294e12cde18e026 unknown_commands=0
2026-12-02 12:42:46 UTC  DONE  all conditions hold
2026-12-02 12:44:04 UTC  DONE  all conditions hold
```
