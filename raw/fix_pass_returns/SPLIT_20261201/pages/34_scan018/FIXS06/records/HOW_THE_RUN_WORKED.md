# How the run worked: FIXS06_34_018

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS06_34_018

Page: cote 34, scan 18. Written by tools/done.py from out/progress.log, 2026-12-01 11:09:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 13 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:19:59 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=0
2026-12-01 10:21:21 UTC  CROP  P01 P01_c01.jpg scan_box=178,45,391,156 size=700x365 on=page.jpg
2026-12-01 10:21:21 UTC  CROP  P02 P02_c01.jpg scan_box=220,41,1112,152 size=700x87 on=page.jpg
2026-12-01 10:21:22 UTC  CROP  P03 P03_c01.jpg scan_box=1187,198,1296,264 size=700x424 on=G01
2026-12-01 10:21:22 UTC  CROP  P04 P04_c01.jpg scan_box=740,284,1115,405 size=700x226
2026-12-01 10:21:22 UTC  CROP  P04 P04_c02.jpg scan_box=1282,284,1671,363 size=700x142
2026-12-01 10:21:22 UTC  CROP  P06 P06_c01.jpg scan_box=855,421,1256,550 size=700x225
2026-12-01 10:21:23 UTC  CROP  P07 P07_c01.jpg scan_box=1052,567,1276,659 size=700x288 on=G02
2026-12-01 10:21:23 UTC  CROP  P10 P10_c01.jpg scan_box=699,896,1134,978 size=700x132
2026-12-01 10:21:24 UTC  CROP  P11 P11_c01.jpg scan_box=589,949,1478,1047 size=700x77 on=G03
2026-12-01 10:21:24 UTC  CROP  P11 P11_c02.jpg scan_box=1180,955,1434,1038 size=700x229 on=G03
2026-12-01 10:21:24 UTC  CROP  P13 P13_c01.jpg scan_box=1198,1037,1453,1103 size=700x181 on=G03
2026-12-01 10:21:25 UTC  CROP  P17 P17_c01.jpg scan_box=722,1453,1319,1562 size=700x128
2026-12-01 10:21:25 UTC  CROP  P18 P18_c01.jpg scan_box=319,1686,604,1755 size=700x169
2026-12-01 10:21:25 UTC  CROP  P18 P18_c02.jpg scan_box=695,1595,1510,1731 size=700x117
2026-12-01 10:21:26 UTC  CROP  P20 P20_c01.jpg scan_box=1021,1885,1100,1953 size=700x603
2026-12-01 10:21:26 UTC  CROP  P22 P22_c01.jpg scan_box=1533,1854,1658,1958 size=700x582 on=G05
2026-12-01 10:21:27 UTC  CROP  P23 P23_c01.jpg scan_box=584,1975,762,2052 size=700x303
2026-12-01 10:21:27 UTC  CROP  P24 P24_c01.jpg scan_box=536,2047,643,2085 size=700x249
2026-12-01 10:21:27 UTC  CROP  P25 P25_c01.jpg scan_box=798,2026,904,2094 size=700x449
2026-12-01 10:22:21 UTC  READINGS  places=25 letters=42 seen_sha256=005279b2b7610350f6a6d5a9ab726cf932d0521ecc574bfa047316f6630d1141
2026-12-01 10:22:40 UTC  CROP  P02 P02_c02.jpg scan_box=1319,123,1375,148 size=700x312 on=G01
2026-12-01 10:22:41 UTC  CROP  P06 P06_c02.jpg scan_box=1062,464,1152,522 size=700x451
2026-12-01 10:22:41 UTC  CROP  P11 P11_c03.jpg scan_box=1094,970,1163,1003 size=700x335 on=G03
2026-12-01 10:22:41 UTC  CROP  P18 P18_c03.jpg scan_box=319,1704,1062,1926 size=700x209
2026-12-01 10:22:42 UTC  CROP  P16 P16_c01.jpg scan_box=1400,1323,1515,1388 size=700x396 on=G04
2026-12-01 10:22:42 UTC  CROP  P12 P12_c01.jpg scan_box=557,1051,789,1144 size=700x281 on=G03
2026-12-01 10:23:11 UTC  CROP  P16 P16_c02.jpg scan_box=1390,1276,1520,1318 size=700x226 on=G04
2026-12-01 10:24:21 UTC  APPLY  places=25 changed=8 page_sha256=4073af05faf53fa59c1501a9ae5c885ad7d15abff91f700f5eb9984efb75d782 answers_sha256=6c9c864186852c95b99f75ae7e0705326ee7750903516d6d9af6750aa5867ad3 unknown_commands=0
2026-12-01 10:24:21 UTC  DONE  all conditions hold
2026-12-01 11:09:20 UTC  APPLY  places=25 changed=8 page_sha256=0455358e15cd22cfe41cf7e9905d983c2ba6d690a895bc73c42d4448d86d0c21 answers_sha256=fa9d22c5f31c80944c1a759f51c73bfcb1e452a18874f808a9c30e350e23ea26 unknown_commands=0
2026-12-01 11:09:21 UTC  DONE  all conditions hold
```
