# How the run worked: Q64_15_64_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_15_64_022

Page: cote 64, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 14:58:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:51:59 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-03 14:53:34 UTC  CROP  P01 P01_c01.jpg scan_box=265,42,343,118 size=700x682
2026-12-03 14:53:34 UTC  CROP  P03 P03_c01.jpg scan_box=762,464,967,535 size=700x242
2026-12-03 14:53:35 UTC  CROP  P04 P04_c01.jpg scan_box=559,545,744,620 size=700x284
2026-12-03 14:53:35 UTC  CROP  P06 P06_c01.jpg scan_box=781,550,893,602 size=700x325
2026-12-03 14:53:35 UTC  CROP  P07 P07_c01.jpg scan_box=927,894,1165,990 size=700x282
2026-12-03 14:53:35 UTC  CROP  P08 P08_c01.jpg scan_box=1412,850,1664,952 size=700x283
2026-12-03 14:53:35 UTC  CROP  P09 P09_c01.jpg scan_box=630,970,980,1082 size=700x224
2026-12-03 14:53:36 UTC  CROP  P10 P10_c01.jpg scan_box=1527,927,1671,1031 size=700x506 on=page.jpg
2026-12-03 14:53:36 UTC  CROP  P12 P12_c01.jpg scan_box=718,1172,797,1267 size=582x700
2026-12-03 14:53:36 UTC  CROP  P15 P15_c01.jpg scan_box=1044,1306,1480,1418 size=700x180
2026-12-03 14:53:36 UTC  CROP  P19 P19_c01.jpg scan_box=1154,1895,1342,1979 size=700x313
2026-12-03 14:53:37 UTC  CROP  P24 P24_c01.jpg scan_box=87,247,252,344 size=700x412 on=page.jpg
2026-12-03 14:53:37 UTC  CROP  P25 P25_c01.jpg scan_box=79,699,264,951 size=514x700 on=page.jpg
2026-12-03 14:55:00 UTC  READINGS  places=13 letters=26 seen_sha256=1bdd61b554555bcba609e38fb1319101c2a5ec459677474a1c99513fd246d7d4
2026-12-03 14:56:23 UTC  CROP  X01 X01_c01.jpg scan_box=658,540,753,617 size=700x567 on=G02
2026-12-03 14:56:23 UTC  CROP  X02 X02_c01.jpg scan_box=274,2029,540,2113 size=700x221 on=G05
2026-12-03 14:58:10 UTC  APPLY  places=13 changed=6 page_sha256=0ceefc758cbb4dfdc120be9d82f13f0faddaf8fee5b08e3a81cb3d58340c1861 answers_sha256=3dd45cfedbcb6ac0d01eb1a8f7973a430cb252fd6bb334f257e1beeaf176cf8e unknown_commands=0
2026-12-03 14:58:11 UTC  DONE  all conditions hold
```
