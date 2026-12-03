# How the run worked: Q156x8_05_156-8_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_05_156-8_026

Page: cote 156-8, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 11:59:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 14 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 7 |
| SKELETON | 6 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 30 |
| low | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |
| kept, without a close-up | 5 |

Changed without a close-up: P06 (none (G02 x0.95)).

## The log

```
2026-12-03 11:50:56 UTC  PLACES  places=34 pictures=5 his=0 placed_by_map=39
2026-12-03 11:52:56 UTC  CROP  P01 P01_c01.jpg scan_box=554,118,869,201 size=700x184
2026-12-03 11:52:56 UTC  CROP  P02 P02_c01.jpg scan_box=460,198,845,318 size=700x218
2026-12-03 11:52:56 UTC  CROP  P04 P04_c01.jpg scan_box=1192,307,1289,364 size=700x411
2026-12-03 11:52:56 UTC  CROP  P05 P05_c01.jpg scan_box=824,378,928,461 size=700x559
2026-12-03 11:52:56 UTC  CROP  P07 P07_c01.jpg scan_box=222,519,530,620 size=700x230
2026-12-03 11:52:56 UTC  CROP  P08 P08_c01.jpg scan_box=1173,448,1492,580 size=700x290
2026-12-03 11:52:56 UTC  CROP  P10 P10_c01.jpg scan_box=1374,556,1630,641 size=700x232
2026-12-03 11:52:57 UTC  CROP  P12 P12_c01.jpg scan_box=536,748,1022,832 size=700x121
2026-12-03 11:52:57 UTC  CROP  P14 P14_c01.jpg scan_box=255,934,395,1020 size=700x430
2026-12-03 11:52:57 UTC  CROP  P14 P14_c02.jpg scan_box=698,904,908,1000 size=700x320
2026-12-03 11:52:57 UTC  CROP  P16 P16_c01.jpg scan_box=1485,945,1608,1032 size=700x495
2026-12-03 11:52:57 UTC  CROP  P17 P17_c01.jpg scan_box=999,891,1658,1019 size=700x136
2026-12-03 11:52:57 UTC  CROP  P18 P18_c01.jpg scan_box=816,1059,1320,1169 size=700x153
2026-12-03 11:52:58 UTC  CROP  P21 P21_c01.jpg scan_box=326,1315,560,1381 size=700x197
2026-12-03 11:52:58 UTC  CROP  P22 P22_c01.jpg scan_box=698,1271,792,1346 size=700x559
2026-12-03 11:52:58 UTC  CROP  P25 P25_c01.jpg scan_box=560,1408,1032,1542 size=700x199
2026-12-03 11:52:58 UTC  CROP  P26 P26_c01.jpg scan_box=702,1504,803,1589 size=700x589
2026-12-03 11:52:58 UTC  CROP  P27 P27_c01.jpg scan_box=921,1496,1092,1580 size=700x344
2026-12-03 11:52:58 UTC  CROP  P28 P28_c01.jpg scan_box=411,1673,713,1827 size=700x357
2026-12-03 11:52:58 UTC  CROP  P28 P28_c02.jpg scan_box=1035,1640,1484,1753 size=700x176
2026-12-03 11:52:59 UTC  CROP  P28 P28_c03.jpg scan_box=1023,1748,1233,1824 size=700x253
2026-12-03 11:52:59 UTC  CROP  P29 P29_c01.jpg scan_box=255,1888,398,1974 size=700x421
2026-12-03 11:52:59 UTC  CROP  P31 P31_c01.jpg scan_box=1254,1843,1521,1928 size=700x223
2026-12-03 11:52:59 UTC  CROP  P32 P32_c01.jpg scan_box=951,1934,1160,2036 size=700x342
2026-12-03 11:52:59 UTC  CROP  P33 P33_c01.jpg scan_box=289,2032,492,2129 size=700x334
2026-12-03 11:52:59 UTC  CROP  P34 P34_c01.jpg scan_box=713,2017,887,2116 size=700x398
2026-12-03 11:53:00 UTC  CROP  P35 P35_c01.jpg scan_box=1090,2095,1192,2171 size=700x522
2026-12-03 11:53:00 UTC  CROP  P36 P36_c01.jpg scan_box=610,2173,902,2272 size=700x237
2026-12-03 11:53:00 UTC  CROP  P37 P37_c01.jpg scan_box=1308,2213,1439,2295 size=700x438
2026-12-03 11:53:00 UTC  CROP  P39 P39_c01.jpg scan_box=1098,2293,1292,2359 size=700x238
2026-12-03 11:53:00 UTC  CROP  P40 P40_c01.jpg scan_box=20,1718,242,2107 size=399x700 on=G05
2026-12-03 11:54:50 UTC  CROP  P40 P40_c02.jpg scan_box=20,1696,298,2136 size=442x700 on=G05
2026-12-03 11:54:50 UTC  CROP  X01 X01_c01.jpg scan_box=1132,113,1213,194 size=700x700 on=G01
2026-12-03 11:56:02 UTC  READINGS  places=34 letters=66 seen_sha256=3299699afee6c833bbbb905df8f7158093a5b801276d05dd0f456c25b5f32691
2026-12-03 11:59:10 UTC  APPLY  places=34 changed=19 page_sha256=d12e9768120cbca7fc77727294632bf141478b7475dd800d0bb15ea61f9d2861 answers_sha256=4b811fe71959099435ee848ad4ac9b221980f5418473df972de4d967ecad7fab unknown_commands=0
2026-12-03 11:59:10 UTC  DONE  all conditions hold
```
