# How the run worked: P78_01_78_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_01_78_004

Page: cote 78, scan 4. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 18:39:55 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=15
2026-12-01 18:40:39 UTC  CROP  P01 P01_c01.jpg scan_box=1256,62,1490,130 size=700x203
2026-12-01 18:40:41 UTC  CROP  P03 P03_c01.jpg scan_box=753,414,869,512 size=700x591
2026-12-01 18:40:42 UTC  CROP  P04 P04_c01.jpg scan_box=283,562,388,619 size=700x380
2026-12-01 18:40:43 UTC  CROP  P06 P06_c01.jpg scan_box=1407,541,1533,616 size=700x417
2026-12-01 18:40:44 UTC  CROP  P07 P07_c01.jpg scan_box=635,661,719,732 size=700x592
2026-12-01 18:40:45 UTC  CROP  P09 P09_c01.jpg scan_box=1292,770,1618,851 size=700x174 on=G03
2026-12-01 18:40:46 UTC  CROP  P10 P10_c01.jpg scan_box=280,1096,422,1179 size=700x409
2026-12-01 18:40:47 UTC  CROP  P11 P11_c01.jpg scan_box=1029,1539,1387,1608 size=700x135
2026-12-01 18:40:48 UTC  CROP  P13 P13_c01.jpg scan_box=1066,1725,1394,1837 size=700x239
2026-12-01 18:40:48 UTC  CROP  P14 P14_c01.jpg scan_box=1065,2007,1216,2103 size=700x445
2026-12-01 18:40:49 UTC  CROP  P16 P16_c01.jpg scan_box=31,2065,96,2133 size=669x700
2026-12-01 18:40:50 UTC  CROP  P17 P17_c01.jpg scan_box=39,1969,108,2034 size=700x659
2026-12-01 18:40:50 UTC  CROP  P18 P18_c01.jpg scan_box=45,1881,119,1938 size=700x539
2026-12-01 18:40:51 UTC  CROP  P19 P19_c01.jpg scan_box=205,1998,587,2220 size=700x407
2026-12-01 18:40:52 UTC  CROP  P20 P20_c01.jpg scan_box=23,1430,268,1658 size=700x651
2026-12-01 18:41:26 UTC  CROP  P15 P15_c01.jpg scan_box=1318,2209,1500,2299 size=700x346
2026-12-01 18:41:27 UTC  CROP  P10 P10_c02.jpg scan_box=263,1202,911,1406 size=700x220 on=page.jpg
2026-12-01 18:41:52 UTC  READINGS  places=15 letters=30 seen_sha256=ac155b6320dacaf729cfe56a18c561d79a0dd6e93490fd082a70f32e7342cfc7
2026-12-01 18:43:33 UTC  APPLY  places=15 changed=3 page_sha256=757b3d13ae5606db7abf566207a91aa05c387a4801a945580ac160f300d32407 answers_sha256=9627e55116586a6369bf6a255e1bfeb2b34fdb0c6f12f1b5e03228ba00263159 unknown_commands=0
2026-12-01 18:43:33 UTC  DONE  all conditions hold
```
