# How the run worked: Q29_03_29_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_03_29_045

Page: cote 29, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:59 UTC  PLACES  places=13 pictures=3 his=5 placed_by_map=17
2026-12-03 15:20:43 UTC  CROP  P01 P01_c01.jpg scan_box=1039,100,1342,204 size=700x240
2026-12-03 15:20:43 UTC  CROP  P02 P02_c01.jpg scan_box=293,282,583,349 size=700x162
2026-12-03 15:20:43 UTC  CROP  P03 P03_c01.jpg scan_box=443,343,591,429 size=700x407
2026-12-03 15:20:44 UTC  CROP  P04 P04_c01.jpg scan_box=1433,401,1686,523 size=700x338 on=page.jpg
2026-12-03 15:20:44 UTC  CROP  P05 P05_c01.jpg scan_box=601,655,1042,780 size=700x198
2026-12-03 15:20:44 UTC  CROP  P06 P06_c01.jpg scan_box=366,832,475,897 size=700x417
2026-12-03 15:20:44 UTC  CROP  P09 P09_c01.jpg scan_box=620,881,826,1002 size=700x411
2026-12-03 15:20:45 UTC  CROP  P10 P10_c01.jpg scan_box=1062,890,1338,982 size=700x233
2026-12-03 15:20:45 UTC  CROP  P11 P11_c01.jpg scan_box=434,1032,631,1112 size=700x284
2026-12-03 15:20:45 UTC  CROP  P12 P12_c01.jpg scan_box=940,990,1119,1087 size=700x379
2026-12-03 15:20:45 UTC  CROP  P13 P13_c01.jpg scan_box=856,1113,1043,1194 size=700x303
2026-12-03 15:20:46 UTC  CROP  P15 P15_c01.jpg scan_box=1458,1320,1666,1408 size=700x296
2026-12-03 15:20:46 UTC  CROP  P17 P17_c01.jpg scan_box=641,1733,742,1847 size=620x700
2026-12-03 15:20:46 UTC  CROP  P17 P17_c02.jpg scan_box=1415,1723,1508,1792 size=700x519
2026-12-03 15:21:33 UTC  CROP  P17 P17_c03.jpg scan_box=342,1755,623,1840 size=700x212
2026-12-03 15:22:12 UTC  READINGS  places=13 letters=25 seen_sha256=f38c1a24f5e85cf34e0a424993c394358750279968574e2f400292c71822d431
2026-12-03 15:22:51 UTC  CROP  P07 P07_c01.jpg scan_box=669,808,759,877 size=700x537
2026-12-03 15:24:40 UTC  APPLY  places=13 changed=7 page_sha256=c650dda3bf81ff80883db554a41f6757a457e292942a80f1267d2319aae8bed5 answers_sha256=fa0cbd26eff6fd9cc745b6b992371bfc991bf1ebe73fc1c4e38ba498ec5c3c36 unknown_commands=0
2026-12-03 15:24:40 UTC  DONE  all conditions hold
```
