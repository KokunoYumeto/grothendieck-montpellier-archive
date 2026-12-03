# How the run worked: Q156x1_03_156-1_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_03_156-1_012

Page: cote 156-1, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:41 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=21
2026-12-03 15:25:37 UTC  CROP  P01 P01_c01.jpg scan_box=253,77,418,201 size=700x526
2026-12-03 15:25:38 UTC  CROP  P03 P03_c01.jpg scan_box=891,400,979,454 size=700x430
2026-12-03 15:25:38 UTC  CROP  P06 P06_c01.jpg scan_box=315,1000,388,1056 size=700x537
2026-12-03 15:25:38 UTC  CROP  P07 P07_c01.jpg scan_box=286,1078,345,1170 size=449x700
2026-12-03 15:25:38 UTC  CROP  P08 P08_c01.jpg scan_box=465,1080,547,1158 size=700x666
2026-12-03 15:25:39 UTC  CROP  P09 P09_c01.jpg scan_box=823,1195,919,1263 size=700x496
2026-12-03 15:25:39 UTC  CROP  P10 P10_c01.jpg scan_box=439,1278,545,1378 size=700x660
2026-12-03 15:25:39 UTC  CROP  P12 P12_c01.jpg scan_box=625,1436,783,1515 size=700x350
2026-12-03 15:25:40 UTC  CROP  P13 P13_c01.jpg scan_box=612,1527,813,1612 size=700x296
2026-12-03 15:25:40 UTC  CROP  P14 P14_c01.jpg scan_box=803,1720,972,1790 size=700x290
2026-12-03 15:25:40 UTC  CROP  P15 P15_c01.jpg scan_box=1221,1822,1309,1877 size=700x438
2026-12-03 15:25:40 UTC  CROP  P17 P17_c01.jpg scan_box=1174,1920,1615,2018 size=700x156
2026-12-03 15:25:41 UTC  CROP  P18 P18_c01.jpg scan_box=1029,2002,1180,2077 size=700x348
2026-12-03 15:25:41 UTC  CROP  P20 P20_c01.jpg scan_box=886,2101,1086,2169 size=700x238
2026-12-03 15:25:41 UTC  CROP  P21 P21_c01.jpg scan_box=761,2182,875,2251 size=700x424
2026-12-03 15:25:41 UTC  CROP  X01 X01_c01.jpg scan_box=582,222,763,383 size=700x623 on=G01
2026-12-03 15:26:41 UTC  READINGS  places=15 letters=30 seen_sha256=7f359a919fe118805222d6de9f1b227f58c77ca3ca921a2597be451098eab161
2026-12-03 15:29:12 UTC  APPLY  places=15 changed=10 page_sha256=068f9dffaa2b554887b33b3dca417a846e8f74fa373d0205f3b843738aeecb10 answers_sha256=7853d6313ed696d88bb0839354cc946f4b5bc2fe45aaa6f36953231415a600fc unknown_commands=0
2026-12-03 15:29:12 UTC  DONE  all conditions hold
```
