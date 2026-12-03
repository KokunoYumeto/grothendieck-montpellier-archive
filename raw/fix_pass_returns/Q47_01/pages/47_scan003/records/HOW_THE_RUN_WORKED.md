# How the run worked: Q47_01_47_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q47_01_47_003

Page: cote 47, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 12:29:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| PLAIN | 3 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:44:28 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=35
2026-12-03 11:46:00 UTC  CROP  P02 P02_c01.jpg scan_box=616,142,1445,231 size=700x75
2026-12-03 11:46:00 UTC  CROP  P06 P06_c01.jpg scan_box=889,219,1422,297 size=700x102
2026-12-03 11:46:01 UTC  CROP  P09 P09_c01.jpg scan_box=1411,277,1575,339 size=700x265
2026-12-03 11:46:01 UTC  CROP  P10 P10_c01.jpg scan_box=1465,276,1616,339 size=700x292
2026-12-03 11:46:02 UTC  CROP  P11 P11_c01.jpg scan_box=376,470,885,553 size=700x114
2026-12-03 11:46:02 UTC  CROP  P13 P13_c01.jpg scan_box=482,591,1112,694 size=700x114
2026-12-03 11:46:03 UTC  CROP  P16 P16_c01.jpg scan_box=1117,747,1329,822 size=700x248
2026-12-03 11:46:03 UTC  CROP  P17 P17_c01.jpg scan_box=623,1034,755,1130 size=700x509
2026-12-03 11:46:03 UTC  CROP  P18 P18_c01.jpg scan_box=441,1162,704,1268 size=700x282
2026-12-03 11:46:04 UTC  CROP  P19 P19_c01.jpg scan_box=716,1311,957,1391 size=700x232
2026-12-03 11:46:05 UTC  CROP  P20 P20_c01.jpg scan_box=1187,1239,1416,1322 size=700x254
2026-12-03 11:46:05 UTC  CROP  P21 P21_c01.jpg scan_box=210,1507,427,1590 size=700x268 on=G04
2026-12-03 11:46:31 UTC  CROP  P22 P22_c01.jpg scan_box=571,1462,992,1549 size=700x145
2026-12-03 11:46:31 UTC  CROP  P23 P23_c01.jpg scan_box=1160,1430,1266,1505 size=700x495
2026-12-03 11:46:32 UTC  CROP  P24 P24_c01.jpg scan_box=1606,1409,1647,1480 size=404x700
2026-12-03 11:46:32 UTC  CROP  P25 P25_c01.jpg scan_box=235,1595,378,1670 size=700x367
2026-12-03 11:46:33 UTC  CROP  P28 P28_c01.jpg scan_box=1414,1591,1481,1651 size=700x627
2026-12-03 11:46:33 UTC  CROP  P29 P29_c01.jpg scan_box=602,1735,679,1799 size=700x582
2026-12-03 11:46:34 UTC  CROP  P31 P31_c01.jpg scan_box=228,1870,492,1943 size=700x194
2026-12-03 11:46:34 UTC  CROP  P32 P32_c01.jpg scan_box=227,1973,332,2022 size=700x327
2026-12-03 11:46:35 UTC  CROP  P34 P34_c01.jpg scan_box=851,1892,1011,1965 size=700x319
2026-12-03 11:46:35 UTC  CROP  P35 P35_c01.jpg scan_box=507,1986,670,2098 size=700x481
2026-12-03 11:46:36 UTC  CROP  P35 P35_c02.jpg scan_box=815,1973,1003,2078 size=700x391
2026-12-03 11:46:37 UTC  CROP  P36 P36_c01.jpg scan_box=11,247,354,776 size=454x700 on=page.jpg
2026-12-03 11:46:37 UTC  CROP  P36 P36_c02.jpg scan_box=11,665,343,1225 size=415x700 on=page.jpg
2026-12-03 11:46:38 UTC  CROP  P36 P36_c03.jpg scan_box=11,1156,377,1694 size=476x700 on=page.jpg
2026-12-03 11:46:38 UTC  CROP  P36 P36_c04.jpg scan_box=11,1518,346,2017 size=470x700 on=page.jpg
2026-12-03 11:47:20 UTC  CROP  P03 P03_c01.jpg scan_box=1455,158,1596,217 size=700x293
2026-12-03 11:47:20 UTC  CROP  P31 P31_c02.jpg scan_box=203,1865,283,1941 size=700x665
2026-12-03 11:48:01 UTC  READINGS  places=24 letters=47 seen_sha256=bf3937941c7afc1903c06b23b80c12cd7dd619e6f35df3bc109a0da68c7e7189
2026-12-03 11:49:02 UTC  CROP  P35 P35_c03.jpg scan_box=707,2007,815,2076 size=700x447
2026-12-03 11:49:02 UTC  CROP  P36 P36_c05.jpg scan_box=11,768,217,936 size=700x571 on=page.jpg
2026-12-03 11:51:29 UTC  APPLY  places=24 changed=11 page_sha256=903b486887c7a4645c1046964d8839b9e49c0783c8e3b2e74e05cc1cfb48fc3f answers_sha256=6361e87e881ff72930ff4c0aa164877ea4140935ec1a34645d4f11b347cff9ce unknown_commands=0
2026-12-03 11:51:30 UTC  DONE  all conditions hold
2026-12-03 12:24:10 UTC  APPLY  places=24 changed=11 page_sha256=cfe4f70ac74aa3d40646226f3bfa3c635ca6db4a0495a63c24f46f5c32cc9e01 answers_sha256=b820f0863a8d2b7e58b63631912006cfbeb501040251749331ea63dff1a8e9d6 unknown_commands=0
2026-12-03 12:24:11 UTC  DONE  all conditions hold
2026-12-03 12:29:06 UTC  DONE  all conditions hold
```
