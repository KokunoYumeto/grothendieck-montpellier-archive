# How the run worked: Q64_05_64_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_05_64_150

Page: cote 64, scan 150. Written by tools/done.py from out/progress.log, 2026-12-03 08:45:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:31:12 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-03 08:32:35 UTC  CROP  P01 P01_c01.jpg scan_box=584,77,993,173 size=700x164
2026-12-03 08:32:35 UTC  CROP  P01 P01_c02.jpg scan_box=1519,23,1676,99 size=700x339
2026-12-03 08:32:35 UTC  CROP  P04 P04_c01.jpg scan_box=1354,456,1486,546 size=700x477
2026-12-03 08:32:36 UTC  CROP  P06 P06_c01.jpg scan_box=1208,582,1341,669 size=700x458
2026-12-03 08:32:36 UTC  CROP  P07 P07_c01.jpg scan_box=874,692,1110,789 size=700x288
2026-12-03 08:32:36 UTC  CROP  P08 P08_c01.jpg scan_box=549,793,679,896 size=700x555
2026-12-03 08:32:36 UTC  CROP  P09 P09_c01.jpg scan_box=1184,832,1343,924 size=700x405
2026-12-03 08:32:36 UTC  CROP  P10 P10_c01.jpg scan_box=1401,815,1571,934 size=700x490
2026-12-03 08:32:36 UTC  CROP  P11 P11_c01.jpg scan_box=516,951,1067,1068 size=700x149
2026-12-03 08:32:37 UTC  CROP  P12 P12_c01.jpg scan_box=1372,926,1526,1038 size=700x509
2026-12-03 08:32:37 UTC  CROP  P13 P13_c01.jpg scan_box=538,1092,678,1169 size=700x385
2026-12-03 08:32:37 UTC  CROP  P14 P14_c01.jpg scan_box=832,1181,955,1288 size=700x609
2026-12-03 08:32:37 UTC  CROP  P16 P16_c01.jpg scan_box=1003,1465,1312,1567 size=700x231
2026-12-03 08:32:37 UTC  CROP  P17 P17_c01.jpg scan_box=1364,1456,1650,1546 size=700x220
2026-12-03 08:32:37 UTC  CROP  P18 P18_c01.jpg scan_box=257,1740,364,1830 size=700x589
2026-12-03 08:32:37 UTC  CROP  P18 P18_c02.jpg scan_box=826,1692,1019,1815 size=700x446
2026-12-03 08:32:38 UTC  CROP  P19 P19_c01.jpg scan_box=848,1933,940,2010 size=700x586
2026-12-03 08:32:38 UTC  CROP  P19 P19_c02.jpg scan_box=1299,1922,1528,2011 size=700x272
2026-12-03 08:32:38 UTC  CROP  P21 P21_c01.jpg scan_box=624,2119,1018,2208 size=700x158
2026-12-03 08:33:57 UTC  CROP  P20 P20_c01.jpg scan_box=828,2046,937,2115 size=700x443
2026-12-03 08:34:28 UTC  READINGS  places=16 letters=30 seen_sha256=ea267868644b51728ed57099abe5a0439ed774b15bd080d70b8d933d8c5002a0
2026-12-03 08:35:27 UTC  CROP  X01 X01_c01.jpg scan_box=855,1946,918,2000 size=700x600 on=G05
2026-12-03 08:35:27 UTC  CROP  X02 X02_c01.jpg scan_box=921,2141,999,2203 size=700x556 on=G05
2026-12-03 08:36:35 UTC  APPLY  places=16 changed=8 page_sha256=38329dde808a9198abdf6e354388b9133caeda38502754de477fe948deeba5e8 answers_sha256=578be981193e7abe144619a2ef18d3ea75ad1ced25371a3e57fc85666e1054fb unknown_commands=0
2026-12-03 08:36:35 UTC  DONE  all conditions hold
2026-12-03 08:45:45 UTC  DONE  all conditions hold
```
