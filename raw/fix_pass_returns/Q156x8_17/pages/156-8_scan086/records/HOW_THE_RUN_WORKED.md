# How the run worked: Q156x8_17_156-8_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_17_156-8_086

Page: cote 156-8, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 14:19:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:41:44 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=19
2026-12-03 13:43:12 UTC  CROP  P01 P01_c01.jpg scan_box=878,208,1149,286 size=700x201
2026-12-03 13:43:12 UTC  CROP  P01 P01_c02.jpg scan_box=1214,185,1451,304 size=700x351
2026-12-03 13:43:12 UTC  CROP  P02 P02_c01.jpg scan_box=443,384,662,492 size=700x345
2026-12-03 13:43:12 UTC  CROP  P02 P02_c02.jpg scan_box=712,367,1064,611 size=700x485
2026-12-03 13:43:12 UTC  CROP  P03 P03_c01.jpg scan_box=527,592,728,691 size=700x345
2026-12-03 13:43:12 UTC  CROP  P03 P03_c02.jpg scan_box=1182,591,1577,688 size=700x172
2026-12-03 13:43:13 UTC  CROP  P04 P04_c01.jpg scan_box=1220,252,1327,319 size=700x438 on=G01
2026-12-03 13:43:13 UTC  CROP  P05 P05_c01.jpg scan_box=432,403,526,502 size=665x700 on=G01
2026-12-03 13:43:13 UTC  CROP  P06 P06_c01.jpg scan_box=546,579,662,673 size=700x567 on=G01
2026-12-03 13:43:13 UTC  CROP  P08 P08_c01.jpg scan_box=741,791,966,868 size=700x240
2026-12-03 13:43:13 UTC  CROP  P09 P09_c01.jpg scan_box=629,859,775,952 size=700x446
2026-12-03 13:43:13 UTC  CROP  P09 P09_c02.jpg scan_box=808,873,1057,1008 size=700x380
2026-12-03 13:43:14 UTC  CROP  P09 P09_c03.jpg scan_box=1459,871,1548,940 size=700x543
2026-12-03 13:43:14 UTC  CROP  P11 P11_c01.jpg scan_box=657,1015,1068,1094 size=700x135
2026-12-03 13:43:14 UTC  CROP  P12 P12_c01.jpg scan_box=367,1104,566,1182 size=700x274
2026-12-03 13:43:14 UTC  CROP  P13 P13_c01.jpg scan_box=231,1181,387,1273 size=700x413
2026-12-03 13:43:14 UTC  CROP  P14 P14_c01.jpg scan_box=909,1140,1511,1229 size=700x103
2026-12-03 13:43:14 UTC  CROP  P15 P15_c01.jpg scan_box=386,1271,650,1371 size=700x265
2026-12-03 13:43:15 UTC  CROP  P15 P15_c02.jpg scan_box=892,1265,1204,1344 size=700x177
2026-12-03 13:43:15 UTC  CROP  P16 P16_c01.jpg scan_box=877,1456,1467,1561 size=700x125
2026-12-03 13:43:15 UTC  CROP  P16 P16_c02.jpg scan_box=210,1516,654,1620 size=700x164
2026-12-03 13:43:15 UTC  CROP  P16 P16_c03.jpg scan_box=860,1563,1657,1652 size=700x78
2026-12-03 13:43:15 UTC  CROP  P17 P17_c01.jpg scan_box=252,1792,334,1850 size=700x495
2026-12-03 13:43:16 UTC  CROP  P18 P18_c01.jpg scan_box=547,1770,836,1896 size=700x305
2026-12-03 13:43:16 UTC  CROP  P19 P19_c01.jpg scan_box=1073,1728,1611,1806 size=700x101
2026-12-03 13:43:16 UTC  CROP  P21 P21_c01.jpg scan_box=259,2003,355,2074 size=700x518
2026-12-03 13:43:16 UTC  CROP  P23 P23_c01.jpg scan_box=56,433,293,578 size=700x428 on=G01
2026-12-03 13:43:16 UTC  CROP  P24 P24_c01.jpg scan_box=1204,379,1655,535 size=700x242 on=G01
2026-12-03 13:43:16 UTC  CROP  P25 P25_c01.jpg scan_box=23,1065,275,1631 size=312x700
2026-12-03 13:43:47 UTC  CROP  P16 P16_c04.jpg scan_box=1263,1462,1441,1544 size=700x322
2026-12-03 13:44:22 UTC  READINGS  places=21 letters=40 seen_sha256=9a6e95a03c1335959db8be75eaf35f1cdacb502bafc34ca4c6147dc072bf2cfe
2026-12-03 13:44:44 UTC  CROP  P12 P12_c02.jpg scan_box=1277,1005,1476,1086 size=700x285
2026-12-03 13:44:44 UTC  CROP  P16 P16_c05.jpg scan_box=1249,1390,1444,1542 size=700x546
2026-12-03 13:44:44 UTC  CROP  P23 P23_c02.jpg scan_box=0,382,323,610 size=700x494 on=page.jpg
2026-12-03 13:46:43 UTC  APPLY  places=21 changed=9 page_sha256=04be64790667581f8e5a54dac53a5076dda9863c2f523155b0e545a69d1d4515 answers_sha256=84675f3b5ac1fa6b25645e0f3932c74d787d0d70062d36bc00198129204f26bb unknown_commands=0
2026-12-03 13:46:43 UTC  DONE  all conditions hold
2026-12-03 14:19:51 UTC  DONE  all conditions hold
```
