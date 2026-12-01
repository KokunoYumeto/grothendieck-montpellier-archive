# How the run worked: R79_10_79_115

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R79_10_79_115

Page: cote 79, scan 115. Written by tools/done.py from out/progress.log, 2026-12-01 18:07:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:45:32 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=11
2026-12-01 17:46:19 UTC  CROP  P02 P02_c01.jpg scan_box=346,182,406,258 size=553x700
2026-12-01 17:46:19 UTC  CROP  P04 P04_c01.jpg scan_box=1432,177,1645,230 size=700x174
2026-12-01 17:46:20 UTC  CROP  P07 P07_c01.jpg scan_box=922,361,1411,434 size=700x104
2026-12-01 17:46:20 UTC  CROP  P11 P11_c01.jpg scan_box=1206,476,1294,528 size=700x414
2026-12-01 17:46:20 UTC  CROP  P14 P14_c01.jpg scan_box=1188,546,1641,664 size=700x182
2026-12-01 17:46:20 UTC  CROP  P15 P15_c01.jpg scan_box=1031,642,1354,800 size=700x342
2026-12-01 17:46:21 UTC  CROP  P16 P16_c01.jpg scan_box=1143,782,1297,887 size=700x477
2026-12-01 17:46:21 UTC  CROP  P20 P20_c01.jpg scan_box=744,1381,860,1466 size=700x513
2026-12-01 17:46:22 UTC  CROP  P23 P23_c01.jpg scan_box=1042,1623,1154,1721 size=700x612
2026-12-01 17:46:22 UTC  CROP  P24 P24_c01.jpg scan_box=1101,1762,1229,1886 size=700x678 on=G03
2026-12-01 17:46:22 UTC  CROP  P24 P24_c02.jpg scan_box=1363,1743,1467,1846 size=700x693 on=G03
2026-12-01 17:47:15 UTC  READINGS  places=10 letters=20 seen_sha256=8e37003975d01f283e4ebd22eb9554608e8548c897779d42964b5848ab081290
2026-12-01 17:47:53 UTC  CROP  P24 P24_c03.jpg scan_box=629,1780,788,1867 size=700x383
2026-12-01 17:48:30 UTC  APPLY  places=10 changed=8 page_sha256=9fcbc064eb4e4c429d9945eb9a6d2fb709774f0d45e8b0f3d595a7ca4ea7bc92 answers_sha256=af78967b45aaa48ed9394c190ffb86741e0483259c108c0cdbc857ff414d301a unknown_commands=0
2026-12-01 17:48:31 UTC  DONE  all conditions hold
2026-12-01 18:07:48 UTC  DONE  all conditions hold
```
