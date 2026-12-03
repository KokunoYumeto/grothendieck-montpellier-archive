# How the run worked: Q156x2_04_156-2_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_04_156-2_017

Page: cote 156-2, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:42:30 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=24
2026-12-03 14:44:06 UTC  CROP  P01 P01_c01.jpg scan_box=240,188,894,322 size=700x143
2026-12-03 14:44:06 UTC  CROP  P02 P02_c01.jpg scan_box=248,327,511,396 size=700x184
2026-12-03 14:44:06 UTC  CROP  P03 P03_c01.jpg scan_box=1150,262,1639,415 size=700x219
2026-12-03 14:44:07 UTC  CROP  P04 P04_c01.jpg scan_box=502,527,646,673 size=690x700
2026-12-03 14:44:07 UTC  CROP  P10 P10_c01.jpg scan_box=846,815,1030,927 size=700x426
2026-12-03 14:44:07 UTC  CROP  P14 P14_c01.jpg scan_box=269,1149,630,1256 size=700x207
2026-12-03 14:44:07 UTC  CROP  P15 P15_c01.jpg scan_box=786,1076,1183,1251 size=700x309
2026-12-03 14:44:07 UTC  CROP  P15 P15_c02.jpg scan_box=1191,1027,1573,1203 size=700x323
2026-12-03 14:44:08 UTC  CROP  P16 P16_c01.jpg scan_box=265,1290,644,1388 size=700x181
2026-12-03 14:44:08 UTC  CROP  P17 P17_c01.jpg scan_box=195,1407,432,1592 size=700x546
2026-12-03 14:44:08 UTC  CROP  P18 P18_c01.jpg scan_box=289,1555,613,1661 size=700x229
2026-12-03 14:44:08 UTC  CROP  P19 P19_c01.jpg scan_box=283,1652,598,1806 size=700x342
2026-12-03 14:44:08 UTC  CROP  P20 P20_c01.jpg scan_box=687,1649,782,1724 size=700x553
2026-12-03 14:44:08 UTC  CROP  P21 P21_c01.jpg scan_box=618,1769,956,1876 size=700x222
2026-12-03 14:44:09 UTC  CROP  P22 P22_c01.jpg scan_box=627,1965,982,2133 size=700x331
2026-12-03 14:44:09 UTC  CROP  P23 P23_c01.jpg scan_box=698,2134,973,2229 size=700x242
2026-12-03 14:44:09 UTC  CROP  P23 P23_c02.jpg scan_box=1079,2076,1360,2199 size=700x306
2026-12-03 14:44:09 UTC  CROP  P24 P24_c01.jpg scan_box=920,2200,1113,2261 size=700x221
2026-12-03 14:44:09 UTC  CROP  P25 P25_c01.jpg scan_box=28,636,232,782 size=700x501 on=G01
2026-12-03 14:44:10 UTC  CROP  P26 P26_c01.jpg scan_box=19,1465,189,1621 size=700x642 on=G04
2026-12-03 14:44:10 UTC  CROP  P27 P27_c01.jpg scan_box=45,2271,118,2341 size=700x671 on=G05
2026-12-03 14:46:00 UTC  READINGS  places=21 letters=41 seen_sha256=3abe7f1ae6d0a6a221e49eaf79ec5f76fee8f81f1eceec88344b6d0151a7981d
2026-12-03 14:48:30 UTC  CROP  P22 P22_c02.jpg scan_box=812,2069,943,2136 size=700x358
2026-12-03 14:48:30 UTC  CROP  P24 P24_c02.jpg scan_box=702,2243,1181,2341 size=700x143
2026-12-03 14:48:30 UTC  CROP  P25 P25_c02.jpg scan_box=32,546,239,695 size=700x504 on=G02
2026-12-03 14:48:30 UTC  CROP  P27 P27_c02.jpg scan_box=32,546,239,695 size=700x504 on=G02
2026-12-03 14:50:48 UTC  APPLY  places=21 changed=4 page_sha256=c12ca3a51ce0505ba09ca37970a29e6471a73f20a7b90d2f658e6379f41f433f answers_sha256=a185f133ceb6dc1fbdcc55cfa626838c119ae1f8750e18e9e07ca22a6c12c5a0 unknown_commands=0
2026-12-03 14:50:48 UTC  DONE  all conditions hold
2026-12-03 15:04:49 UTC  DONE  all conditions hold
```
