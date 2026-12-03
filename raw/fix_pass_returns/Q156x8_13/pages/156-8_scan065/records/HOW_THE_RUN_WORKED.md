# How the run worked: Q156x8_13_156-8_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_13_156-8_065

Page: cote 156-8, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 12:15:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:45:36 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=31
2026-12-03 11:47:23 UTC  CROP  P01 P01_c01.jpg scan_box=1349,99,1437,184 size=700x676
2026-12-03 11:47:23 UTC  CROP  P02 P02_c01.jpg scan_box=1239,265,1326,372 size=569x700
2026-12-03 11:47:23 UTC  CROP  P03 P03_c01.jpg scan_box=788,359,948,447 size=700x385
2026-12-03 11:47:23 UTC  CROP  P04 P04_c01.jpg scan_box=1339,348,1423,416 size=700x567
2026-12-03 11:47:23 UTC  CROP  P06 P06_c01.jpg scan_box=420,581,504,659 size=700x650
2026-12-03 11:47:24 UTC  CROP  P08 P08_c01.jpg scan_box=1012,650,1157,709 size=700x285
2026-12-03 11:47:24 UTC  CROP  P10 P10_c01.jpg scan_box=1454,581,1552,679 size=700x700
2026-12-03 11:47:24 UTC  CROP  P11 P11_c01.jpg scan_box=1495,626,1590,691 size=700x479
2026-12-03 11:47:24 UTC  CROP  P13 P13_c01.jpg scan_box=955,720,1032,809 size=606x700
2026-12-03 11:47:24 UTC  CROP  P17 P17_c01.jpg scan_box=1242,939,1348,1006 size=700x442
2026-12-03 11:47:25 UTC  CROP  P18 P18_c01.jpg scan_box=555,1173,678,1273 size=700x569
2026-12-03 11:47:25 UTC  CROP  P18 P18_c02.jpg scan_box=1084,1139,1423,1235 size=700x198
2026-12-03 11:47:25 UTC  CROP  P19 P19_c01.jpg scan_box=889,1367,1448,1507 size=700x175
2026-12-03 11:47:25 UTC  CROP  P20 P20_c01.jpg scan_box=355,1557,722,1710 size=700x292
2026-12-03 11:47:25 UTC  CROP  P21 P21_c01.jpg scan_box=1001,1549,1265,1674 size=700x331
2026-12-03 11:47:25 UTC  CROP  P25 P25_c01.jpg scan_box=366,1906,485,1970 size=700x376
2026-12-03 11:47:26 UTC  CROP  P28 P28_c01.jpg scan_box=982,1903,1189,2005 size=700x345
2026-12-03 11:47:26 UTC  CROP  P31 P31_c01.jpg scan_box=620,2171,949,2252 size=700x172
2026-12-03 11:47:26 UTC  CROP  P32 P32_c01.jpg scan_box=380,2265,993,2340 size=700x86 on=G05
2026-12-03 11:47:26 UTC  CROP  P32 P32_c02.jpg scan_box=995,2251,1634,2336 size=700x93 on=G05
2026-12-03 11:48:46 UTC  CROP  P18 P18_c03.jpg scan_box=676,1193,807,1286 size=700x497
2026-12-03 11:48:46 UTC  CROP  P32 P32_c03.jpg scan_box=38,2250,141,2330 size=700x544 on=G05
2026-12-03 11:49:31 UTC  READINGS  places=25 letters=46 seen_sha256=4b7d32a4f9f0783ae31a8c04acaa0a5778aad68e21d884bb50c67ed1524be3c3
2026-12-03 11:50:41 UTC  CROP  P13 P13_c02.jpg scan_box=952,704,1059,801 size=700x635
2026-12-03 11:50:41 UTC  CROP  P32 P32_c04.jpg scan_box=425,2288,780,2340 size=700x103 on=G05
2026-12-03 11:52:06 UTC  APPLY  places=25 changed=7 page_sha256=1a321c53fe51062e1c50f0021b73fa16349fed93dbfe66161093353a011f8da4 answers_sha256=a444c8cc892e01aff24c25e28ecef41390dec8c2aee4caa3de1e1ae17719bd73 unknown_commands=0
2026-12-03 11:52:06 UTC  DONE  all conditions hold
2026-12-03 12:15:44 UTC  DONE  all conditions hold
```
