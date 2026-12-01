# How the run worked: FIXA78_77_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA78_77_037

Page: cote 77, scan 37. Written by tools/done.py from out/progress.log, 2026-12-01 15:35:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:08:45 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=12
2026-12-01 15:09:12 UTC  CROP  P01 P01_c01.jpg scan_box=820,199,998,292 size=700x366
2026-12-01 15:09:12 UTC  CROP  P02 P02_c01.jpg scan_box=635,451,833,615 size=700x580
2026-12-01 15:09:12 UTC  CROP  P02 P02_c02.jpg scan_box=829,456,1213,605 size=700x272
2026-12-01 15:09:12 UTC  CROP  P03 P03_c01.jpg scan_box=653,646,874,767 size=700x383
2026-12-01 15:09:12 UTC  CROP  P04 P04_c01.jpg scan_box=1480,653,1572,719 size=700x502
2026-12-01 15:09:12 UTC  CROP  P05 P05_c01.jpg scan_box=792,759,1007,845 size=700x280
2026-12-01 15:09:12 UTC  CROP  P06 P06_c01.jpg scan_box=430,949,691,1085 size=700x365
2026-12-01 15:09:12 UTC  CROP  P06 P06_c02.jpg scan_box=718,968,931,1184 size=690x700
2026-12-01 15:09:12 UTC  CROP  P06 P06_c03.jpg scan_box=930,912,1165,1099 size=700x557
2026-12-01 15:09:12 UTC  CROP  P07 P07_c01.jpg scan_box=684,1376,764,1466 size=622x700
2026-12-01 15:09:12 UTC  CROP  P08 P08_c01.jpg scan_box=821,1377,895,1466 size=582x700
2026-12-01 15:09:12 UTC  CROP  P09 P09_c01.jpg scan_box=893,1376,986,1461 size=700x640
2026-12-01 15:09:12 UTC  CROP  P10 P10_c01.jpg scan_box=1051,1377,1157,1458 size=700x535
2026-12-01 15:09:12 UTC  CROP  P12 P12_c01.jpg scan_box=461,1646,869,1786 size=700x240
2026-12-01 15:09:12 UTC  CROP  P12 P12_c02.jpg scan_box=855,1605,1233,1743 size=700x256
2026-12-01 15:09:12 UTC  CROP  P12 P12_c03.jpg scan_box=1235,1588,1664,1794 size=700x336
2026-12-01 15:09:12 UTC  CROP  P12 P12_c04.jpg scan_box=473,1745,813,1863 size=700x243
2026-12-01 15:09:12 UTC  CROP  P12 P12_c05.jpg scan_box=711,1844,1023,2041 size=700x442
2026-12-01 15:09:12 UTC  CROP  P12 P12_c06.jpg scan_box=732,2033,1059,2170 size=700x293
2026-12-01 15:09:12 UTC  CROP  P14 P14_c01.jpg scan_box=7,1112,291,1622 size=390x700 on=page.jpg
2026-12-01 15:10:04 UTC  READINGS  places=13 letters=20 seen_sha256=fd554f9f34e18d71992294efd28400e1fd642c334f197605f33a529e5b5ed8bb
2026-12-01 15:10:36 UTC  CROP  P06 P06_c04.jpg scan_box=937,952,1021,1026 size=700x617
2026-12-01 15:10:36 UTC  CROP  P12 P12_c07.jpg scan_box=1011,1898,1142,1992 size=700x502
2026-12-01 15:10:36 UTC  CROP  P12 P12_c08.jpg scan_box=1575,1586,1681,1721 size=550x700
2026-12-01 15:10:37 UTC  CROP  P14 P14_c02.jpg scan_box=7,1112,295,1359 size=700x600 on=page.jpg
2026-12-01 15:11:31 UTC  APPLY  places=13 changed=4 page_sha256=c30c6ec52640d435d90f84715089b28ee3815e635118e1c3a2356c781bbae96b answers_sha256=f4c1ea15abf3a3c21c95f88470754b3acdf0c19ce23ed4fa1c7bdb0aef56840d unknown_commands=0
2026-12-01 15:11:34 UTC  DONE  all conditions hold
2026-12-01 15:35:49 UTC  DONE  all conditions hold
```
