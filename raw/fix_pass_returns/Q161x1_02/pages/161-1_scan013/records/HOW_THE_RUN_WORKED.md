# How the run worked: Q161x1_02_161-1_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_02_161-1_013

Page: cote 161-1, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 7 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:48 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=39
2026-12-02 08:44:42 UTC  CROP  P02 P02_c01.jpg scan_box=177,107,254,180 size=700x664
2026-12-02 08:44:42 UTC  CROP  P03 P03_c01.jpg scan_box=855,93,1002,159 size=700x314
2026-12-02 08:44:42 UTC  CROP  P04 P04_c01.jpg scan_box=1010,108,1117,171 size=700x412
2026-12-02 08:44:42 UTC  CROP  P05 P05_c01.jpg scan_box=301,236,424,284 size=700x273
2026-12-02 08:44:42 UTC  CROP  P06 P06_c01.jpg scan_box=1220,214,1417,274 size=700x213
2026-12-02 08:44:43 UTC  CROP  P09 P09_c01.jpg scan_box=812,330,882,400 size=700x700
2026-12-02 08:44:43 UTC  CROP  P10 P10_c01.jpg scan_box=1303,328,1410,391 size=700x412
2026-12-02 08:44:43 UTC  CROP  P11 P11_c01.jpg scan_box=356,376,565,461 size=700x285
2026-12-02 08:44:43 UTC  CROP  P13 P13_c01.jpg scan_box=466,459,606,532 size=700x365
2026-12-02 08:44:43 UTC  CROP  P16 P16_c01.jpg scan_box=412,600,691,680 size=700x201
2026-12-02 08:44:43 UTC  CROP  P20 P20_c01.jpg scan_box=1008,871,1072,943 size=622x700
2026-12-02 08:44:44 UTC  CROP  P26 P26_c01.jpg scan_box=688,1076,849,1145 size=700x300
2026-12-02 08:44:44 UTC  CROP  P28 P28_c01.jpg scan_box=348,1316,528,1464 size=700x576 on=G05
2026-12-02 08:44:44 UTC  CROP  P29 P29_c01.jpg scan_box=359,1282,523,1377 size=700x405
2026-12-02 08:44:44 UTC  CROP  P29 P29_c02.jpg scan_box=265,1345,520,1510 size=700x453
2026-12-02 08:44:44 UTC  CROP  P30 P30_c01.jpg scan_box=307,1515,476,1584 size=700x286
2026-12-02 08:44:44 UTC  CROP  P31 P31_c01.jpg scan_box=882,1275,1379,1348 size=700x103
2026-12-02 08:44:45 UTC  CROP  P31 P31_c02.jpg scan_box=696,1327,1065,1391 size=700x121
2026-12-02 08:44:45 UTC  CROP  P32 P32_c01.jpg scan_box=1225,1335,1649,1416 size=700x134
2026-12-02 08:44:45 UTC  CROP  P35 P35_c01.jpg scan_box=1066,1513,1155,1579 size=700x519
2026-12-02 08:44:45 UTC  CROP  P36 P36_c01.jpg scan_box=271,1658,518,1759 size=700x286
2026-12-02 08:44:45 UTC  CROP  P36 P36_c02.jpg scan_box=411,1763,853,1853 size=700x143
2026-12-02 08:44:45 UTC  CROP  P36 P36_c03.jpg scan_box=602,1644,999,1733 size=700x157
2026-12-02 08:44:45 UTC  CROP  P37 P37_c01.jpg scan_box=99,1885,275,1950 size=700x259 on=G07
2026-12-02 08:44:46 UTC  CROP  P38 P38_c01.jpg scan_box=82,1967,449,2107 size=700x267 on=G07
2026-12-02 08:44:46 UTC  CROP  P38 P38_c02.jpg scan_box=147,2056,436,2216 size=700x388 on=G07
2026-12-02 08:44:46 UTC  CROP  P39 P39_c01.jpg scan_box=582,1891,841,2092 size=700x543 on=G07
2026-12-02 08:44:46 UTC  CROP  P39 P39_c02.jpg scan_box=947,1888,1254,2190 size=700x689 on=G07
2026-12-02 08:44:46 UTC  CROP  P40 P40_c01.jpg scan_box=1275,1887,1647,2181 size=700x553
2026-12-02 08:44:46 UTC  CROP  P41 P41_c01.jpg scan_box=15,747,275,1232 size=375x700 on=page.jpg
2026-12-02 08:45:59 UTC  CROP  P08 P08_c01.jpg scan_box=1391,255,1542,319 size=700x297
2026-12-02 08:45:59 UTC  CROP  P39 P39_c03.jpg scan_box=1052,1944,1282,2052 size=700x329 on=G07
2026-12-02 08:45:59 UTC  CROP  P40 P40_c02.jpg scan_box=1444,1965,1572,2043 size=700x427
2026-12-02 08:46:39 UTC  CROP  P41 P41_c02.jpg scan_box=31,759,271,980 size=700x645 on=page.jpg
2026-12-02 08:46:39 UTC  CROP  P14 P14_c01.jpg scan_box=808,449,929,531 size=700x474
2026-12-02 08:47:45 UTC  READINGS  places=27 letters=52 seen_sha256=99709e5ccb02befc8d7f931dc5e5619280621dadd972d7d1ae12374ad717e0f2
2026-12-02 08:51:15 UTC  APPLY  places=27 changed=15 page_sha256=ad97df730707e1bb825b7028eee4cc42619f93447af578c12f946f20058de2c0 answers_sha256=fdb8172925e34534c0d306735b883f29ffc226a11860ce950408eea4e2c022bc unknown_commands=0
2026-12-02 08:51:16 UTC  DONE  all conditions hold
2026-12-02 09:03:09 UTC  DONE  all conditions hold
```
