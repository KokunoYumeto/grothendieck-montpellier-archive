# How the run worked: Q157x1_11_157-1_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_11_157-1_052

Page: cote 157-1, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:17 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=22
2026-12-03 15:10:48 UTC  CROP  P01 P01_c01.jpg scan_box=782,210,867,288 size=700x642
2026-12-03 15:10:48 UTC  CROP  P01 P01_c02.jpg scan_box=1009,325,1116,417 size=700x602
2026-12-03 15:10:48 UTC  CROP  P02 P02_c01.jpg scan_box=447,709,603,785 size=700x341
2026-12-03 15:10:49 UTC  CROP  P03 P03_c01.jpg scan_box=223,932,515,1000 size=700x163
2026-12-03 15:10:49 UTC  CROP  P04 P04_c01.jpg scan_box=561,921,712,979 size=700x269
2026-12-03 15:10:49 UTC  CROP  P05 P05_c01.jpg scan_box=228,1025,631,1099 size=700x129
2026-12-03 15:10:49 UTC  CROP  P06 P06_c01.jpg scan_box=217,1092,454,1189 size=700x286
2026-12-03 15:10:50 UTC  CROP  P07 P07_c01.jpg scan_box=643,1057,744,1137 size=700x554
2026-12-03 15:10:50 UTC  CROP  P08 P08_c01.jpg scan_box=958,1018,1451,1107 size=700x126
2026-12-03 15:10:50 UTC  CROP  P10 P10_c01.jpg scan_box=666,1586,870,1667 size=700x278
2026-12-03 15:10:50 UTC  CROP  P11 P11_c01.jpg scan_box=1252,1514,1386,1601 size=700x454
2026-12-03 15:10:50 UTC  CROP  P14 P14_c01.jpg scan_box=1083,1817,1167,1905 size=668x700
2026-12-03 15:10:51 UTC  CROP  P15 P15_c01.jpg scan_box=365,1894,590,2014 size=700x373
2026-12-03 15:10:51 UTC  CROP  P17 P17_c01.jpg scan_box=999,2074,1101,2152 size=700x535
2026-12-03 15:10:51 UTC  CROP  P21 P21_c01.jpg scan_box=934,2238,1038,2339 size=700x680
2026-12-03 15:10:51 UTC  CROP  P22 P22_c01.jpg scan_box=1468,2235,1662,2335 size=700x361
2026-12-03 15:12:07 UTC  CROP  P11 P11_c02.jpg scan_box=1363,1525,1437,1604 size=656x700
2026-12-03 15:12:07 UTC  CROP  P08 P08_c02.jpg scan_box=1281,1027,1424,1103 size=700x372
2026-12-03 15:13:09 UTC  READINGS  places=15 letters=15 seen_sha256=1a634dedd5f389301e153f0e08b27e3fa83f31b88bceaa38772b1c603763c0ea
2026-12-03 15:15:30 UTC  CROP  P01 P01_c03.jpg scan_box=840,327,914,397 size=700x662
2026-12-03 15:15:30 UTC  CROP  X01 X01_c01.jpg scan_box=826,1755,1104,1849 size=700x237 on=G03
2026-12-03 15:15:30 UTC  CROP  X02 X02_c01.jpg scan_box=1311,1790,1467,1869 size=700x354 on=G03
2026-12-03 15:15:31 UTC  CROP  X03 X03_c01.jpg scan_box=1453,2241,1571,2324 size=700x492 on=G03
2026-12-03 15:17:56 UTC  APPLY  places=15 changed=13 page_sha256=874beaee3a7a15977c3aaf06101f51af6703c928ec59edc83f34608dee932064 answers_sha256=7e553b34770b414d9bb28944021ebd50c0823ae38e6502978c141e8b4f6a81d8 unknown_commands=0
2026-12-03 15:17:56 UTC  DONE  all conditions hold
```
