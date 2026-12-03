# How the run worked: Q156x7_20_156-7_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_20_156-7_105

Page: cote 156-7, scan 105. Written by tools/done.py from out/progress.log, 2026-12-03 11:59:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:48:02 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=51
2026-12-03 11:51:29 UTC  CROP  P01 P01_c01.jpg scan_box=847,19,945,72 size=700x379
2026-12-03 11:51:29 UTC  CROP  P02 P02_c01.jpg scan_box=643,78,732,140 size=700x488
2026-12-03 11:51:30 UTC  CROP  P13 P13_c01.jpg scan_box=826,380,1044,457 size=700x247
2026-12-03 11:51:30 UTC  CROP  P21 P21_c01.jpg scan_box=1203,613,1415,708 size=700x314
2026-12-03 11:51:31 UTC  CROP  P23 P23_c01.jpg scan_box=547,753,638,827 size=700x569
2026-12-03 11:51:31 UTC  CROP  P26 P26_c01.jpg scan_box=385,858,461,926 size=700x626
2026-12-03 11:51:31 UTC  CROP  P31 P31_c01.jpg scan_box=941,1071,1024,1150 size=700x666
2026-12-03 11:51:32 UTC  CROP  P32 P32_c01.jpg scan_box=325,1194,639,1285 size=700x203
2026-12-03 11:51:32 UTC  CROP  P35 P35_c01.jpg scan_box=345,1272,1116,1382 size=700x100
2026-12-03 11:51:33 UTC  CROP  P37 P37_c01.jpg scan_box=666,1459,852,1539 size=700x301
2026-12-03 11:51:33 UTC  CROP  P40 P40_c01.jpg scan_box=1275,1636,1649,1747 size=700x208
2026-12-03 11:51:33 UTC  CROP  P45 P45_c01.jpg scan_box=1542,1793,1664,1908 size=700x660
2026-12-03 11:51:34 UTC  CROP  P46 P46_c01.jpg scan_box=566,1981,661,2057 size=700x560
2026-12-03 11:51:34 UTC  CROP  P48 P48_c01.jpg scan_box=1483,1941,1641,2017 size=700x337
2026-12-03 11:51:35 UTC  CROP  P49 P49_c01.jpg scan_box=390,2067,1595,2272 size=700x119
2026-12-03 11:51:35 UTC  CROP  P50 P50_c01.jpg scan_box=1126,2122,1389,2235 size=700x301
2026-12-03 11:51:36 UTC  CROP  P52 P52_c01.jpg scan_box=47,1021,423,1345 size=700x603 on=page.jpg
2026-12-03 11:51:36 UTC  CROP  P53 P53_c01.jpg scan_box=203,1177,455,1460 size=623x700 on=page.jpg
2026-12-03 11:51:37 UTC  CROP  P55 P55_c01.jpg scan_box=0,1236,451,1875 size=494x700 on=page.jpg
2026-12-03 11:54:05 UTC  READINGS  places=22 letters=43 seen_sha256=ae6138bf6c0b8755f546dcfa2d9752f4483c025716b4b821370e98e6d52b7403
2026-12-03 11:55:59 UTC  CROP  P52 P52_c02.jpg scan_box=328,580,398,657 size=636x700 on=G01
2026-12-03 11:56:00 UTC  CROP  P53 P53_c02.jpg scan_box=59,1053,359,1289 size=700x551 on=page.jpg
2026-12-03 11:57:07 UTC  CROP  P33 P33_c01.jpg scan_box=662,1180,876,1278 size=700x321
2026-12-03 11:57:07 UTC  CROP  P44 P44_c01.jpg scan_box=924,1836,1189,1958 size=700x322
2026-12-03 11:59:32 UTC  APPLY  places=22 changed=14 page_sha256=65e9372f1fcef990f04fa3d1a4a5c58f11455e01643f398ea8559ae27f5c383d answers_sha256=99581a228ee64585ce6248fa0e118752d9fc9ed5855407b0fdcdc6fe51c22442 unknown_commands=0
2026-12-03 11:59:32 UTC  DONE  all conditions hold
```
