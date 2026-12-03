# How the run worked: Q25_25_25_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_25_25_120

Page: cote 25, scan 120. Written by tools/done.py from out/progress.log, 2026-12-03 19:02:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| mine | 15 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 29 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:47:44 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=37
2026-12-03 18:49:19 UTC  CROP  P01 P01_c01.jpg scan_box=1069,130,1125,187 size=688x700
2026-12-03 18:49:20 UTC  CROP  P03 P03_c01.jpg scan_box=420,316,845,399 size=700x137
2026-12-03 18:49:20 UTC  CROP  P05 P05_c01.jpg scan_box=777,411,1057,462 size=700x128
2026-12-03 18:49:20 UTC  CROP  P07 P07_c01.jpg scan_box=629,505,739,599 size=700x598
2026-12-03 18:49:21 UTC  CROP  P08 P08_c01.jpg scan_box=969,553,1059,606 size=700x412
2026-12-03 18:49:21 UTC  CROP  P10 P10_c01.jpg scan_box=807,691,998,762 size=700x260
2026-12-03 18:49:22 UTC  CROP  P11 P11_c01.jpg scan_box=1497,698,1665,758 size=700x250
2026-12-03 18:49:22 UTC  CROP  P12 P12_c01.jpg scan_box=940,765,1540,826 size=700x71
2026-12-03 18:49:23 UTC  CROP  P13 P13_c01.jpg scan_box=200,830,523,880 size=700x108
2026-12-03 18:49:23 UTC  CROP  P15 P15_c01.jpg scan_box=199,871,352,959 size=700x403
2026-12-03 18:49:23 UTC  CROP  P16 P16_c01.jpg scan_box=794,907,1069,965 size=700x148
2026-12-03 18:49:24 UTC  CROP  P18 P18_c01.jpg scan_box=1473,893,1663,980 size=700x321
2026-12-03 18:49:24 UTC  CROP  P19 P19_c01.jpg scan_box=199,966,340,1030 size=700x318
2026-12-03 18:49:25 UTC  CROP  P23 P23_c01.jpg scan_box=408,1255,494,1317 size=700x505
2026-12-03 18:49:25 UTC  CROP  P26 P26_c01.jpg scan_box=350,1331,972,1395 size=700x72
2026-12-03 18:49:25 UTC  CROP  P28 P28_c01.jpg scan_box=663,1485,944,1532 size=700x117
2026-12-03 18:49:26 UTC  CROP  P29 P29_c01.jpg scan_box=1538,1566,1633,1629 size=700x464
2026-12-03 18:49:26 UTC  CROP  P30 P30_c01.jpg scan_box=192,1574,602,1626 size=700x89
2026-12-03 18:49:27 UTC  CROP  P33 P33_c01.jpg scan_box=192,1651,631,1714 size=700x100
2026-12-03 18:49:27 UTC  CROP  P34 P34_c01.jpg scan_box=190,1694,324,1741 size=700x246
2026-12-03 18:49:27 UTC  CROP  P37 P37_c01.jpg scan_box=1552,1997,1626,2066 size=700x653
2026-12-03 18:49:28 UTC  CROP  P38 P38_c01.jpg scan_box=286,15,824,122 size=700x139 on=page.jpg
2026-12-03 18:49:28 UTC  CROP  P38 P38_c02.jpg scan_box=762,15,1312,122 size=700x136 on=page.jpg
2026-12-03 18:49:29 UTC  CROP  P38 P38_c03.jpg scan_box=1262,11,1659,118 size=700x189 on=page.jpg
2026-12-03 18:52:05 UTC  READINGS  places=22 letters=22 seen_sha256=36db79c18550b0e75e0a048cb152400c44fbbc71dbbf7cbf2886ac67dc383d9d
2026-12-03 18:53:22 UTC  CROP  P03 P03_c02.jpg scan_box=420,323,499,386 size=700x558 on=G01
2026-12-03 18:53:23 UTC  CROP  X01 X01_c01.jpg scan_box=958,1047,1260,1107 size=700x139 on=G04
2026-12-03 18:54:32 UTC  CROP  X02 X02_c01.jpg scan_box=642,835,705,894 size=700x656 on=G03
2026-12-03 18:54:33 UTC  CROP  X03 X03_c01.jpg scan_box=189,1403,291,1453 size=700x343 on=G06
2026-12-03 18:54:33 UTC  CROP  X04 X04_c01.jpg scan_box=425,1612,507,1682 size=700x598 on=G06
2026-12-03 18:54:33 UTC  CROP  X05 X05_c01.jpg scan_box=588,1478,670,1535 size=700x487 on=G06
2026-12-03 18:57:45 UTC  CROP  X06 X06_c01.jpg scan_box=1502,913,1613,971 size=700x366 on=G03
2026-12-03 18:57:46 UTC  CROP  P21 P21_c01.jpg scan_box=678,7,786,95 size=700x570 on=page.jpg
2026-12-03 18:59:29 UTC  APPLY  places=22 changed=29 page_sha256=d559c3981ee178dbad4d4fed8f51cb666047ea844d18d707205953da9ff611c4 answers_sha256=08b26699c0a9497b222ed1c026f8c6faea370cafc7797bb71eeee5d6153e18da unknown_commands=0
2026-12-03 18:59:29 UTC  DONE-NOT-YET  1 missing
2026-12-03 18:59:35 UTC  CROP  X07 X07_c01.jpg scan_box=830,259,1051,323 size=700x203 on=G01
2026-12-03 19:00:14 UTC  APPLY  places=22 changed=29 page_sha256=bf7bbd1d4e848876275648072987eb37f27444b2c1120b317a9689fd837f5f9a answers_sha256=08b26699c0a9497b222ed1c026f8c6faea370cafc7797bb71eeee5d6153e18da unknown_commands=0
2026-12-03 19:00:14 UTC  DONE  all conditions hold
2026-12-03 19:02:20 UTC  DONE  all conditions hold
```
