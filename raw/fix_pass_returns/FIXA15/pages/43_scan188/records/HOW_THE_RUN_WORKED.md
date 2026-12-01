# How the run worked: FIXA15_43_188

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA15_43_188

Page: cote 43, scan 188. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:09:16 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=14
2026-12-01 11:09:54 UTC  CROP  P01 P01_c01.jpg scan_box=195,285,338,362 size=700x377
2026-12-01 11:09:54 UTC  CROP  P01 P01_c02.jpg scan_box=367,285,474,361 size=700x497
2026-12-01 11:09:54 UTC  CROP  P01 P01_c03.jpg scan_box=481,277,657,386 size=700x434
2026-12-01 11:09:54 UTC  CROP  P01 P01_c04.jpg scan_box=664,301,727,345 size=700x489
2026-12-01 11:09:55 UTC  CROP  P01 P01_c05.jpg scan_box=798,272,944,348 size=700x364
2026-12-01 11:09:55 UTC  CROP  P01 P01_c06.jpg scan_box=954,269,1045,351 size=700x631
2026-12-01 11:10:05 UTC  CROP  P02 P02_c01.jpg scan_box=1129,278,1350,337 size=700x187
2026-12-01 11:10:05 UTC  CROP  P03 P03_c01.jpg scan_box=1350,334,1403,378 size=700x581 on=G01
2026-12-01 11:10:05 UTC  CROP  P04 P04_c01.jpg scan_box=1380,475,1664,572 size=700x239
2026-12-01 11:10:06 UTC  CROP  P05 P05_c01.jpg scan_box=563,671,943,764 size=700x171
2026-12-01 11:10:06 UTC  CROP  P06 P06_c01.jpg scan_box=635,760,813,860 size=700x393
2026-12-01 11:10:06 UTC  CROP  P07 P07_c01.jpg scan_box=441,1055,628,1149 size=700x352
2026-12-01 11:10:17 UTC  CROP  P08 P08_c01.jpg scan_box=536,1253,709,1338 size=700x344
2026-12-01 11:10:17 UTC  CROP  P09 P09_c01.jpg scan_box=712,1250,907,1340 size=700x323
2026-12-01 11:10:17 UTC  CROP  P10 P10_c01.jpg scan_box=964,1241,1047,1330 size=653x700
2026-12-01 11:10:17 UTC  CROP  P11 P11_c01.jpg scan_box=1362,1457,1594,1545 size=700x266
2026-12-01 11:10:17 UTC  CROP  P12 P12_c01.jpg scan_box=299,1659,572,1741 size=700x210
2026-12-01 11:10:17 UTC  CROP  P13 P13_c01.jpg scan_box=324,1734,389,1825 size=500x700
2026-12-01 11:10:30 UTC  CROP  P14 P14_c01.jpg scan_box=1436,1938,1590,2015 size=700x350
2026-12-01 11:10:31 UTC  CROP  P15 P15_c01.jpg scan_box=852,2014,1013,2080 size=700x287
2026-12-01 11:10:31 UTC  CROP  P01 P01_c07.jpg scan_box=575,292,636,393 size=423x700
2026-12-01 11:10:31 UTC  CROP  P06 P06_c02.jpg scan_box=672,765,748,853 size=605x700
2026-12-01 11:10:31 UTC  CROP  P04 P04_c02.jpg scan_box=1426,480,1503,537 size=700x518
2026-12-01 11:10:31 UTC  CROP  P07 P07_c02.jpg scan_box=555,1066,884,1140 size=700x157
2026-12-01 11:11:17 UTC  READINGS  places=15 letters=26 seen_sha256=250ba5ad38c99acfc4d5aa6f373f76f91b801cbd23955ec4e1a1fcf64d4c0cf0
2026-12-01 11:11:33 UTC  CROP  P12 P12_c02.jpg scan_box=574,1644,707,1732 size=700x463
2026-12-01 11:11:33 UTC  CROP  P02 P02_c02.jpg scan_box=1182,276,1348,330 size=700x228
2026-12-01 11:11:33 UTC  CROP  P03 P03_c02.jpg scan_box=1343,471,1432,530 size=700x464 on=G02
2026-12-01 11:11:33 UTC  CROP  P06 P06_c03.jpg scan_box=695,760,752,847 size=459x700
2026-12-01 11:11:33 UTC  CROP  P09 P09_c02.jpg scan_box=777,1271,904,1338 size=700x369
2026-12-01 11:11:33 UTC  CROP  P11 P11_c02.jpg scan_box=1362,1469,1529,1535 size=700x277
2026-12-01 11:12:22 UTC  CROP  P08 P08_c02.jpg scan_box=436,1253,706,1347 size=700x244
2026-12-01 11:12:22 UTC  CROP  P01 P01_c08.jpg scan_box=668,301,718,341 size=700x560
2026-12-01 11:12:22 UTC  CROP  P15 P15_c02.jpg scan_box=920,2017,1009,2065 size=700x378
2026-12-01 11:12:22 UTC  CROP  P14 P14_c02.jpg scan_box=1492,1938,1577,1994 size=700x461
2026-12-01 11:13:13 UTC  APPLY  places=15 changed=6 page_sha256=2e5a6c073551f7e8e22fc769df192a68c6fe458833171d7dbc26529c7f1ee4ae answers_sha256=5f39ec22df49de379d6cc2a3bc10a2be7f18962d436c8eeb53370c93e8354b3c unknown_commands=0
2026-12-01 11:13:29 UTC  DONE  all conditions hold
2026-12-01 11:20:12 UTC  DONE  all conditions hold
```
