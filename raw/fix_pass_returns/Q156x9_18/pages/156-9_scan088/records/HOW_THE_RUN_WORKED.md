# How the run worked: Q156x9_18_156-9_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_18_156-9_088

Page: cote 156-9, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 14:58:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:54:36 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-03 14:55:33 UTC  CROP  P01 P01_c01.jpg scan_box=443,141,501,219 size=521x700
2026-12-03 14:55:33 UTC  CROP  P02 P02_c01.jpg scan_box=1245,131,1597,226 size=700x189
2026-12-03 14:55:33 UTC  CROP  P04 P04_c01.jpg scan_box=547,410,618,482 size=690x700
2026-12-03 14:55:33 UTC  CROP  P04 P04_c02.jpg scan_box=694,397,1041,527 size=700x262
2026-12-03 14:55:34 UTC  CROP  P05 P05_c01.jpg scan_box=615,557,836,790 size=664x700
2026-12-03 14:55:34 UTC  CROP  P06 P06_c01.jpg scan_box=744,904,938,1013 size=700x393
2026-12-03 14:55:34 UTC  CROP  P07 P07_c01.jpg scan_box=745,1351,815,1423 size=681x700
2026-12-03 14:55:34 UTC  CROP  P08 P08_c01.jpg scan_box=220,1657,874,1790 size=700x142
2026-12-03 14:55:35 UTC  CROP  P08 P08_c02.jpg scan_box=1015,1562,1607,1750 size=700x222
2026-12-03 14:55:35 UTC  CROP  P09 P09_c01.jpg scan_box=1348,1634,1450,1717 size=700x570 on=G03
2026-12-03 14:55:35 UTC  CROP  P09 P09_c02.jpg scan_box=256,1814,365,1896 size=700x527
2026-12-03 14:55:35 UTC  CROP  P11 P11_c01.jpg scan_box=253,1968,450,2043 size=700x266
2026-12-03 14:55:35 UTC  CROP  P14 P14_c01.jpg scan_box=257,2112,830,2205 size=700x114
2026-12-03 14:55:36 UTC  CROP  P15 P15_c01.jpg scan_box=693,2178,1033,2305 size=700x261
2026-12-03 14:55:36 UTC  CROP  P15 P15_c02.jpg scan_box=1244,2179,1512,2269 size=700x235
2026-12-03 14:56:20 UTC  READINGS  places=11 letters=20 seen_sha256=e262165b13c0f8be4322d75af9eb9cb6b7260a4dc28feeacf17916efc57b5c1b
2026-12-03 14:58:55 UTC  APPLY  places=11 changed=9 page_sha256=f50755a54cfdad4f0699f99adecd4affead4d92fb969f6b508c56a08a8e83edb answers_sha256=f289bf411cbc7a8a2bef36ee6fcc41e603a2e4d3626d5711ece8008f9f0122bf unknown_commands=0
2026-12-03 14:58:55 UTC  DONE  all conditions hold
```
