# How the run worked: Q156x6_01_156-6_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_01_156-6_036

Page: cote 156-6, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 08:52:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| HIS | 3 |
| INK | 5 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: P26 (none (G05 x0.73)).

## The log

```
2026-12-03 08:47:40 UTC  PLACES  places=23 pictures=5 his=4 placed_by_map=28
2026-12-03 08:48:31 UTC  CROP  P01 P01_c01.jpg scan_box=523,136,879,199 size=700x124
2026-12-03 08:48:31 UTC  CROP  P01 P01_c02.jpg scan_box=956,93,1048,179 size=700x654
2026-12-03 08:48:32 UTC  CROP  P01 P01_c03.jpg scan_box=1074,218,1313,297 size=700x231
2026-12-03 08:48:32 UTC  CROP  P01 P01_c04.jpg scan_box=664,308,732,363 size=700x566
2026-12-03 08:48:32 UTC  CROP  P01 P01_c05.jpg scan_box=999,286,1364,371 size=700x163
2026-12-03 08:48:32 UTC  CROP  P02 P02_c01.jpg scan_box=275,436,372,504 size=700x491
2026-12-03 08:48:32 UTC  CROP  P04 P04_c01.jpg scan_box=1086,894,1324,985 size=700x268
2026-12-03 08:48:32 UTC  CROP  P05 P05_c01.jpg scan_box=1400,895,1454,954 size=641x700
2026-12-03 08:48:33 UTC  CROP  P06 P06_c01.jpg scan_box=887,960,1059,1032 size=700x293
2026-12-03 08:48:33 UTC  CROP  P09 P09_c01.jpg scan_box=261,1216,465,1308 size=700x316
2026-12-03 08:48:33 UTC  CROP  P10 P10_c01.jpg scan_box=520,1205,850,1300 size=700x202
2026-12-03 08:48:33 UTC  CROP  P11 P11_c01.jpg scan_box=1013,1170,1113,1257 size=700x609
2026-12-03 08:48:33 UTC  CROP  P12 P12_c01.jpg scan_box=1571,1160,1649,1245 size=642x700
2026-12-03 08:48:33 UTC  CROP  P13 P13_c01.jpg scan_box=453,1310,936,1375 size=700x94
2026-12-03 08:48:34 UTC  CROP  P14 P14_c01.jpg scan_box=1047,1338,1150,1415 size=700x523
2026-12-03 08:48:34 UTC  CROP  P15 P15_c01.jpg scan_box=283,1486,403,1554 size=700x397
2026-12-03 08:48:34 UTC  CROP  P16 P16_c01.jpg scan_box=546,1426,867,1530 size=700x227
2026-12-03 08:48:34 UTC  CROP  P18 P18_c01.jpg scan_box=457,1633,541,1689 size=700x467
2026-12-03 08:48:34 UTC  CROP  P20 P20_c01.jpg scan_box=555,1690,757,1749 size=700x204
2026-12-03 08:48:34 UTC  CROP  P23 P23_c01.jpg scan_box=1155,1716,1207,1777 size=597x700
2026-12-03 08:48:35 UTC  CROP  P24 P24_c01.jpg scan_box=1315,1685,1464,1754 size=700x324
2026-12-03 08:48:35 UTC  CROP  P25 P25_c01.jpg scan_box=381,2010,656,2083 size=700x186
2026-12-03 08:48:35 UTC  CROP  P28 P28_c01.jpg scan_box=579,2155,1120,2245 size=700x116
2026-12-03 08:48:35 UTC  CROP  P28 P28_c02.jpg scan_box=638,2218,952,2322 size=700x232
2026-12-03 08:48:35 UTC  CROP  P28 P28_c03.jpg scan_box=1194,2171,1598,2295 size=700x215
2026-12-03 08:50:01 UTC  READINGS  places=23 letters=43 seen_sha256=1157b8770c3163141d4e18990a76761085be924731ae4c7f7e3585b4e4700b8d
2026-12-03 08:52:27 UTC  APPLY  places=23 changed=7 page_sha256=b3f815258d2e230f3622fdaf79487866c837bf7bfed20937d641298ac2a2e6a9 answers_sha256=bfa2e16bdd4d51cfb0f2a1b488207c747c83a86370f47d881e84ff2bc961c104 unknown_commands=0
2026-12-03 08:52:27 UTC  DONE  all conditions hold
```
