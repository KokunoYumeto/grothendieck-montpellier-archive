# How the run worked: FIXA30_79_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA30_79_006

Page: cote 79, scan 6. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:11:14 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=15
2026-12-01 15:11:31 UTC  CROP  P01 P01_c01.jpg scan_box=979,74,1226,137 size=700x179
2026-12-01 15:11:31 UTC  CROP  P02 P02_c01.jpg scan_box=1375,186,1562,258 size=700x270
2026-12-01 15:11:31 UTC  CROP  P03 P03_c01.jpg scan_box=579,550,696,615 size=700x389
2026-12-01 15:11:31 UTC  CROP  P03 P03_c02.jpg scan_box=707,489,829,588 size=700x568
2026-12-01 15:11:31 UTC  CROP  P03 P03_c03.jpg scan_box=1024,508,1093,590 size=589x700
2026-12-01 15:11:31 UTC  CROP  P05 P05_c01.jpg scan_box=671,708,871,797 size=700x312
2026-12-01 15:11:31 UTC  CROP  P05 P05_c02.jpg scan_box=893,709,1172,792 size=700x208
2026-12-01 15:11:31 UTC  CROP  P06 P06_c01.jpg scan_box=770,871,866,945 size=700x540
2026-12-01 15:11:31 UTC  CROP  P07 P07_c01.jpg scan_box=604,1118,709,1198 size=700x533
2026-12-01 15:11:31 UTC  CROP  P07 P07_c02.jpg scan_box=783,1090,1112,1207 size=700x249
2026-12-01 15:11:31 UTC  CROP  P07 P07_c03.jpg scan_box=1117,1060,1205,1184 size=497x700
2026-12-01 15:11:31 UTC  CROP  P07 P07_c04.jpg scan_box=1288,1091,1627,1211 size=700x248
2026-12-01 15:11:31 UTC  CROP  P10 P10_c01.jpg scan_box=1039,1355,1154,1431 size=700x463
2026-12-01 15:11:31 UTC  CROP  P11 P11_c01.jpg scan_box=351,1486,663,1633 size=700x330
2026-12-01 15:11:31 UTC  CROP  P11 P11_c02.jpg scan_box=678,1478,992,1613 size=700x301
2026-12-01 15:11:32 UTC  CROP  P11 P11_c03.jpg scan_box=1051,1469,1557,1630 size=700x223
2026-12-01 15:11:32 UTC  CROP  P11 P11_c04.jpg scan_box=353,1606,924,1718 size=700x137
2026-12-01 15:11:32 UTC  CROP  P11 P11_c05.jpg scan_box=910,1607,1520,1717 size=700x126
2026-12-01 15:11:32 UTC  CROP  P12 P12_c01.jpg scan_box=477,1728,672,1828 size=700x359
2026-12-01 15:11:32 UTC  CROP  P13 P13_c01.jpg scan_box=1177,1695,1444,1795 size=700x262
2026-12-01 15:11:32 UTC  CROP  P14 P14_c01.jpg scan_box=900,1859,1006,1939 size=700x528
2026-12-01 15:11:32 UTC  CROP  P16 P16_c01.jpg scan_box=1450,1820,1619,1917 size=700x402
2026-12-01 15:11:32 UTC  CROP  P17 P17_c01.jpg scan_box=299,2108,394,2186 size=700x575
2026-12-01 15:11:32 UTC  CROP  P19 P19_c01.jpg scan_box=649,2151,894,2246 size=700x271
2026-12-01 15:11:32 UTC  CROP  P19 P19_c02.jpg scan_box=892,2133,1165,2221 size=700x226
2026-12-01 15:11:55 UTC  READINGS  places=15 letters=21 seen_sha256=d953be92c7d880f15eb8c4ccf58469de3956714e348a3589832b4f1a64ee4f02
2026-12-01 15:12:47 UTC  APPLY  places=15 changed=1 page_sha256=96b7d7784ac821fa344250110a159a2de079489f0ee80d872698618dddc2d0cc answers_sha256=aba031d8f5fbb96d6dd1b3b68a40cc10a01aabaff545a9be9109519a501dc551 unknown_commands=0
2026-12-01 15:12:50 UTC  DONE  all conditions hold
2026-12-01 15:39:46 UTC  DONE  all conditions hold
```
