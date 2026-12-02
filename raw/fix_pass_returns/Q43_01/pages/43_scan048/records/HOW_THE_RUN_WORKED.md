# How the run worked: Q43_01_43_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_01_43_048

Page: cote 43, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 9 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 14 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:16 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=22
2026-12-02 08:50:08 UTC  CROP  P01 P01_c01.jpg scan_box=702,59,831,170 size=700x602
2026-12-02 08:50:08 UTC  CROP  P02 P02_c01.jpg scan_box=777,210,962,278 size=700x257
2026-12-02 08:50:08 UTC  CROP  P03 P03_c01.jpg scan_box=528,297,726,402 size=700x371
2026-12-02 08:50:09 UTC  CROP  P03 P03_c02.jpg scan_box=716,300,1116,547 size=700x432
2026-12-02 08:50:09 UTC  CROP  P04 P04_c01.jpg scan_box=1254,84,1556,244 size=700x371 on=G01
2026-12-02 08:50:10 UTC  CROP  P05 P05_c01.jpg scan_box=1352,209,1521,408 size=594x700 on=G01
2026-12-02 08:50:10 UTC  CROP  P06 P06_c01.jpg scan_box=1355,348,1474,578 size=362x700 on=G01
2026-12-02 08:50:10 UTC  CROP  P07 P07_c01.jpg scan_box=645,557,1169,654 size=700x130
2026-12-02 08:50:11 UTC  CROP  P08 P08_c01.jpg scan_box=77,591,406,790 size=700x423
2026-12-02 08:50:11 UTC  CROP  P09 P09_c01.jpg scan_box=793,698,1059,770 size=700x189
2026-12-02 08:50:12 UTC  CROP  P10 P10_c01.jpg scan_box=940,790,1113,863 size=700x295
2026-12-02 08:50:12 UTC  CROP  P10 P10_c02.jpg scan_box=1222,796,1517,876 size=700x190
2026-12-02 08:50:12 UTC  CROP  P11 P11_c01.jpg scan_box=1219,914,1604,1055 size=700x256
2026-12-02 08:50:13 UTC  CROP  P11 P11_c02.jpg scan_box=1224,1069,1666,1134 size=700x103
2026-12-02 08:50:13 UTC  CROP  P12 P12_c01.jpg scan_box=581,906,850,1002 size=700x250
2026-12-02 08:50:14 UTC  CROP  P13 P13_c01.jpg scan_box=840,911,1074,1000 size=700x266
2026-12-02 08:50:14 UTC  CROP  P14 P14_c01.jpg scan_box=1227,1146,1611,1210 size=700x117
2026-12-02 08:50:15 UTC  CROP  P15 P15_c01.jpg scan_box=603,1089,882,1244 size=700x389
2026-12-02 08:50:15 UTC  CROP  P16 P16_c01.jpg scan_box=690,1262,844,1356 size=700x427
2026-12-02 08:50:16 UTC  CROP  P17 P17_c01.jpg scan_box=1237,1213,1614,1403 size=700x353
2026-12-02 08:50:16 UTC  CROP  P18 P18_c01.jpg scan_box=190,1384,833,1542 size=700x172
2026-12-02 08:50:17 UTC  CROP  P19 P19_c01.jpg scan_box=1229,1463,1665,1564 size=700x162
2026-12-02 08:50:17 UTC  CROP  P20 P20_c01.jpg scan_box=219,1530,491,1629 size=700x255
2026-12-02 08:50:17 UTC  CROP  P20 P20_c02.jpg scan_box=712,1576,889,1681 size=700x415
2026-12-02 08:50:18 UTC  CROP  P21 P21_c01.jpg scan_box=290,1665,510,1756 size=700x290
2026-12-02 08:50:18 UTC  CROP  P22 P22_c01.jpg scan_box=655,1741,999,1849 size=700x220
2026-12-02 08:50:19 UTC  CROP  P26 P26_c01.jpg scan_box=1212,365,1334,510 size=589x700 on=page.jpg
2026-12-02 08:52:08 UTC  READINGS  places=23 letters=45 seen_sha256=371c8e3b24b34c6a0a51314d87c90bd1613abaf1087ab56f4d36c9d39db0d151
2026-12-02 08:53:30 UTC  CROP  P05 P05_c02.jpg scan_box=1556,168,1629,277 size=469x700 on=G01
2026-12-02 08:53:30 UTC  CROP  P07 P07_c02.jpg scan_box=939,562,1183,647 size=700x244
2026-12-02 08:53:31 UTC  CROP  P11 P11_c03.jpg scan_box=1220,796,1517,876 size=700x189 on=G02
2026-12-02 08:53:31 UTC  CROP  P12 P12_c02.jpg scan_box=840,917,1073,997 size=700x240
2026-12-02 08:53:32 UTC  CROP  P13 P13_c02.jpg scan_box=1407,1071,1666,1130 size=700x159
2026-12-02 08:53:32 UTC  CROP  P18 P18_c02.jpg scan_box=211,1395,448,1490 size=700x281
2026-12-02 08:53:32 UTC  CROP  P26 P26_c02.jpg scan_box=1219,910,1619,1056 size=700x256 on=G03
2026-12-02 08:55:47 UTC  CROP  P11 P11_c04.jpg scan_box=1432,718,1554,876 size=541x700 on=G02
2026-12-02 08:57:44 UTC  APPLY  places=23 changed=19 page_sha256=fb55a9a1615b8978a45770da934d9cb32ceb0fe297f3483fb80bec94f62513c4 answers_sha256=c98e8c797d7be2f02035492da144b5537d3dc7dc8970d94c54f700b1cde8bcf5 unknown_commands=0
2026-12-02 08:57:44 UTC  DONE  all conditions hold
2026-12-02 08:59:41 UTC  APPLY  places=23 changed=19 page_sha256=fb55a9a1615b8978a45770da934d9cb32ceb0fe297f3483fb80bec94f62513c4 answers_sha256=97eaf7f84b1990476b0f28a8ddaf6884835852eb5909d3fa2f8ab88b45ac6854 unknown_commands=0
2026-12-02 08:59:42 UTC  DONE  all conditions hold
2026-12-02 09:01:28 UTC  DONE  all conditions hold
```
