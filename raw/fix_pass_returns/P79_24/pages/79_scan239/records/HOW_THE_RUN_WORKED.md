# How the run worked: P79_24_79_239

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_24_79_239

Page: cote 79, scan 239. Written by tools/done.py from out/progress.log, 2026-12-01 18:42:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:36:06 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=27
2026-12-01 18:37:00 UTC  CROP  P01 P01_c01.jpg scan_box=316,227,615,339 size=700x262 on=G02
2026-12-01 18:37:04 UTC  CROP  P02 P02_c01.jpg scan_box=616,407,716,487 size=700x560
2026-12-01 18:37:15 UTC  CROP  P02 P02_c02.jpg scan_box=1148,448,1257,551 size=700x661
2026-12-01 18:37:18 UTC  CROP  P02 P02_c03.jpg scan_box=1495,416,1620,559 size=612x700
2026-12-01 18:37:21 UTC  CROP  P03 P03_c01.jpg scan_box=991,661,1256,743 size=700x217
2026-12-01 18:37:23 UTC  CROP  P04 P04_c01.jpg scan_box=1310,683,1540,769 size=700x262
2026-12-01 18:37:25 UTC  CROP  P05 P05_c01.jpg scan_box=1327,765,1470,861 size=700x470
2026-12-01 18:37:26 UTC  CROP  P06 P06_c01.jpg scan_box=631,914,1577,1007 size=700x69 on=G02
2026-12-01 18:37:28 UTC  CROP  P07 P07_c01.jpg scan_box=1212,857,1302,928 size=700x552
2026-12-01 18:37:30 UTC  CROP  P09 P09_c01.jpg scan_box=1225,932,1462,1021 size=700x263
2026-12-01 18:37:31 UTC  CROP  P11 P11_c01.jpg scan_box=1212,949,1311,1046 size=700x686
2026-12-01 18:37:33 UTC  CROP  P12 P12_c01.jpg scan_box=1310,979,1651,1060 size=700x166
2026-12-01 18:37:34 UTC  CROP  P13 P13_c01.jpg scan_box=996,1049,1173,1132 size=700x328
2026-12-01 18:38:01 UTC  CROP  P14 P14_c01.jpg scan_box=605,1182,699,1262 size=700x596
2026-12-01 18:38:02 UTC  CROP  P15 P15_c01.jpg scan_box=1580,1121,1664,1204 size=700x692
2026-12-01 18:38:03 UTC  CROP  P16 P16_c01.jpg scan_box=1344,1229,1436,1298 size=700x525
2026-12-01 18:38:04 UTC  CROP  P17 P17_c01.jpg scan_box=1584,1170,1674,1260 size=700x700
2026-12-01 18:38:05 UTC  CROP  P18 P18_c01.jpg scan_box=344,1431,434,1525 size=670x700
2026-12-01 18:38:05 UTC  CROP  P20 P20_c01.jpg scan_box=1048,1363,1128,1460 size=577x700
2026-12-01 18:38:06 UTC  CROP  P22 P22_c01.jpg scan_box=614,1546,723,1635 size=700x572
2026-12-01 18:38:07 UTC  CROP  P23 P23_c01.jpg scan_box=982,1655,1220,1751 size=700x282
2026-12-01 18:38:07 UTC  CROP  P25 P25_c01.jpg scan_box=825,1860,1209,2021 size=700x293
2026-12-01 18:38:08 UTC  CROP  P26 P26_c01.jpg scan_box=511,2164,789,2278 size=700x287
2026-12-01 18:38:10 UTC  CROP  P27 P27_c01.jpg scan_box=1245,2178,1625,2265 size=700x160
2026-12-01 18:38:11 UTC  CROP  P29 P29_c01.jpg scan_box=15,657,491,1236 size=575x700 on=page.jpg
2026-12-01 18:39:11 UTC  CROP  P15 P15_c02.jpg scan_box=1589,1081,1664,1158 size=682x700
2026-12-01 18:39:12 UTC  CROP  P16 P16_c02.jpg scan_box=1304,1179,1391,1255 size=700x611
2026-12-01 18:39:12 UTC  CROP  P19 P19_c01.jpg scan_box=901,1366,982,1457 size=623x700
2026-12-01 18:39:12 UTC  CROP  P26 P26_c02.jpg scan_box=819,2145,1060,2238 size=700x270
2026-12-01 18:39:13 UTC  CROP  P29 P29_c02.jpg scan_box=63,542,591,1036 size=700x655 on=page.jpg
2026-12-01 18:39:13 UTC  CROP  P26 P26_c03.jpg scan_box=337,2212,422,2291 size=700x651
2026-12-01 18:40:09 UTC  READINGS  places=25 letters=49 seen_sha256=e619bc560f16310e02e18ca49be8660e9bc05ff642d9fb4144552e71aa77638f
2026-12-01 18:42:57 UTC  APPLY  places=25 changed=7 page_sha256=5ac5a57c838bd5ba52969f2a2afc2dbe2d34394034f3f61b05487d7abc5fc6cc answers_sha256=2f1503df8c69971106c50537eadef956eeacf1c5c66e1ed109400f55372519fc unknown_commands=0
2026-12-01 18:42:58 UTC  DONE  all conditions hold
```
