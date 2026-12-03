# How the run worked: Q156x7_11_156-7_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_11_156-7_060

Page: cote 156-7, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 11:53:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 9 |
| SKELETON | 8 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 27 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |
| kept, without a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:43:50 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=37
2026-12-03 11:46:04 UTC  CROP  P01 P01_c01.jpg scan_box=250,105,355,220 size=639x700
2026-12-03 11:46:04 UTC  CROP  P02 P02_c01.jpg scan_box=1354,115,1635,187 size=700x179
2026-12-03 11:46:04 UTC  CROP  P04 P04_c01.jpg scan_box=303,443,732,525 size=700x134
2026-12-03 11:46:04 UTC  CROP  P06 P06_c01.jpg scan_box=287,616,609,738 size=700x265
2026-12-03 11:46:05 UTC  CROP  P10 P10_c01.jpg scan_box=485,1059,718,1135 size=700x228
2026-12-03 11:46:05 UTC  CROP  P11 P11_c01.jpg scan_box=431,1231,874,1310 size=700x125 on=G04
2026-12-03 11:46:05 UTC  CROP  P12 P12_c01.jpg scan_box=935,1172,1457,1273 size=700x135 on=G04
2026-12-03 11:46:05 UTC  CROP  P17 P17_c01.jpg scan_box=865,1387,1137,1501 size=700x293
2026-12-03 11:46:05 UTC  CROP  P17 P17_c02.jpg scan_box=1405,1378,1594,1460 size=700x304
2026-12-03 11:46:06 UTC  CROP  P20 P20_c01.jpg scan_box=1352,1479,1585,1564 size=700x255
2026-12-03 11:46:06 UTC  CROP  P23 P23_c01.jpg scan_box=833,1578,1038,1720 size=700x485
2026-12-03 11:46:06 UTC  CROP  P24 P24_c01.jpg scan_box=1136,1572,1312,1648 size=700x302
2026-12-03 11:46:06 UTC  CROP  P25 P25_c01.jpg scan_box=1335,1552,1626,1656 size=700x250
2026-12-03 11:46:07 UTC  CROP  P26 P26_c01.jpg scan_box=1073,1682,1288,1797 size=700x374
2026-12-03 11:46:07 UTC  CROP  P28 P28_c01.jpg scan_box=865,1852,1012,1937 size=700x405
2026-12-03 11:46:07 UTC  CROP  P32 P32_c01.jpg scan_box=1181,1936,1356,1991 size=700x220
2026-12-03 11:46:07 UTC  CROP  P36 P36_c01.jpg scan_box=311,2213,407,2304 size=700x664
2026-12-03 11:46:07 UTC  CROP  P37 P37_c01.jpg scan_box=1046,2153,1180,2222 size=700x360
2026-12-03 11:46:08 UTC  CROP  P38 P38_c01.jpg scan_box=15,338,619,957 size=683x700
2026-12-03 11:46:08 UTC  CROP  P39 P39_c01.jpg scan_box=19,1387,339,1762 size=597x700
2026-12-03 11:46:08 UTC  CROP  P40 P40_c01.jpg scan_box=19,390,531,893 size=700x688 on=page.jpg
2026-12-03 11:46:08 UTC  CROP  P41 P41_c01.jpg scan_box=44,1425,287,1611 size=700x536 on=G04
2026-12-03 11:46:08 UTC  CROP  P42 P42_c01.jpg scan_box=34,1572,298,1786 size=700x567 on=G04
2026-12-03 11:47:28 UTC  CROP  P32 P32_c02.jpg scan_box=1290,1923,1520,1998 size=700x228
2026-12-03 11:47:28 UTC  CROP  P38 P38_c02.jpg scan_box=311,295,699,638 size=700x619
2026-12-03 11:47:28 UTC  CROP  P26 P26_c02.jpg scan_box=1009,1669,1117,1760 size=700x590
2026-12-03 11:47:28 UTC  CROP  P40 P40_c02.jpg scan_box=15,586,499,993 size=700x589 on=page.jpg
2026-12-03 11:49:23 UTC  READINGS  places=34 letters=66 seen_sha256=e64595afc86a4d215e9cccf6cb4828db65cf06d0893d80fb0f2745a66a261c74
2026-12-03 11:51:04 UTC  CROP  P26 P26_c03.jpg scan_box=932,1691,1040,1763 size=700x467
2026-12-03 11:51:04 UTC  CROP  P11 P11_c02.jpg scan_box=485,1217,842,1300 size=700x163 on=G04
2026-12-03 11:51:04 UTC  CROP  P42 P42_c02.jpg scan_box=34,1539,294,1666 size=700x342 on=G04
2026-12-03 11:53:24 UTC  APPLY  places=34 changed=11 page_sha256=1a00a53d027de5f820ee2051635796c9fa6a430a7813e4a677618be310d3e8c1 answers_sha256=ab77c6e81af00f09d1e8867bd225d867a475f8b606f95726f8ad6bf40836d5fd unknown_commands=0
2026-12-03 11:53:24 UTC  DONE  all conditions hold
```
