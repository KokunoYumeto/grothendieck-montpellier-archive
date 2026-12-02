# How the run worked: Q126_05_126_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_05_126_028

Page: cote 126, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:46:50 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=30
2026-12-02 08:48:31 UTC  CROP  P02 P02_c01.jpg scan_box=1198,88,1304,152 size=700x423
2026-12-02 08:48:32 UTC  CROP  P03 P03_c01.jpg scan_box=711,190,843,294 size=700x552
2026-12-02 08:48:32 UTC  CROP  P03 P03_c02.jpg scan_box=1032,199,1173,268 size=700x343
2026-12-02 08:48:32 UTC  CROP  P08 P08_c01.jpg scan_box=1329,419,1462,486 size=700x353
2026-12-02 08:48:32 UTC  CROP  P09 P09_c01.jpg scan_box=1564,415,1679,486 size=700x432
2026-12-02 08:48:32 UTC  CROP  P10 P10_c01.jpg scan_box=339,511,620,602 size=700x227 on=G02
2026-12-02 08:48:32 UTC  CROP  P11 P11_c01.jpg scan_box=890,607,993,688 size=700x550
2026-12-02 08:48:33 UTC  CROP  P11 P11_c02.jpg scan_box=901,714,1037,804 size=700x463
2026-12-02 08:48:33 UTC  CROP  P12 P12_c01.jpg scan_box=498,832,614,910 size=700x471
2026-12-02 08:48:33 UTC  CROP  P13 P13_c01.jpg scan_box=1204,811,1379,919 size=700x432
2026-12-02 08:48:33 UTC  CROP  P15 P15_c01.jpg scan_box=786,920,907,1034 size=700x660
2026-12-02 08:48:33 UTC  CROP  P16 P16_c01.jpg scan_box=1165,919,1329,1036 size=700x499
2026-12-02 08:48:34 UTC  CROP  P17 P17_c01.jpg scan_box=603,1209,746,1310 size=700x494
2026-12-02 08:48:34 UTC  CROP  P17 P17_c02.jpg scan_box=864,1211,999,1321 size=700x570
2026-12-02 08:48:34 UTC  CROP  P18 P18_c01.jpg scan_box=349,1433,741,1521 size=700x157
2026-12-02 08:48:34 UTC  CROP  P19 P19_c01.jpg scan_box=757,1485,1023,1601 size=700x305
2026-12-02 08:48:34 UTC  CROP  P20 P20_c01.jpg scan_box=1105,1476,1293,1634 size=700x588
2026-12-02 08:48:34 UTC  CROP  P20 P20_c02.jpg scan_box=1270,1476,1417,1635 size=647x700
2026-12-02 08:48:34 UTC  CROP  P21 P21_c01.jpg scan_box=550,1567,1051,1732 size=700x231
2026-12-02 08:48:35 UTC  CROP  P22 P22_c01.jpg scan_box=1283,1658,1485,1804 size=700x506 on=G04
2026-12-02 08:48:35 UTC  CROP  P23 P23_c01.jpg scan_box=381,1806,676,1867 size=700x145
2026-12-02 08:48:35 UTC  CROP  P24 P24_c01.jpg scan_box=979,1847,1211,1910 size=700x190
2026-12-02 08:48:35 UTC  CROP  P26 P26_c01.jpg scan_box=581,1875,817,1947 size=700x214 on=G05
2026-12-02 08:48:35 UTC  CROP  P26 P26_c02.jpg scan_box=1174,1882,1493,1951 size=700x151 on=G05
2026-12-02 08:48:36 UTC  CROP  P26 P26_c03.jpg scan_box=1485,1937,1609,2012 size=700x423 on=G05
2026-12-02 08:48:36 UTC  CROP  P27 P27_c01.jpg scan_box=198,2017,529,2232 size=700x455
2026-12-02 08:48:36 UTC  CROP  P29 P29_c01.jpg scan_box=645,2089,838,2148 size=700x214
2026-12-02 08:48:36 UTC  CROP  P30 P30_c01.jpg scan_box=796,2147,997,2230 size=700x289
2026-12-02 08:48:36 UTC  CROP  P30 P30_c02.jpg scan_box=1022,2147,1327,2228 size=700x186
2026-12-02 08:51:31 UTC  READINGS  places=25 letters=49 seen_sha256=ed58ae2f5d99bc748d36ef9c3080702687b3a8ec8efeb770229c678193e191fb
2026-12-02 08:52:44 UTC  CROP  P11 P11_c03.jpg scan_box=758,611,898,679 size=700x340
2026-12-02 08:52:44 UTC  CROP  P26 P26_c04.jpg scan_box=872,1938,1432,1995 size=700x71 on=G05
2026-12-02 08:55:11 UTC  APPLY  places=25 changed=13 page_sha256=b9f2e5c19aa77ba6d338e14d779908dd06082e96ead1828846e992757eba997b answers_sha256=931d5e074c3ef86190d377d5d36cf17eb5e4a4d28f88635e08adb49f6c00246c unknown_commands=0
2026-12-02 08:55:11 UTC  DONE  all conditions hold
2026-12-02 09:12:25 UTC  APPLY  places=25 changed=13 page_sha256=b9f2e5c19aa77ba6d338e14d779908dd06082e96ead1828846e992757eba997b answers_sha256=931d5e074c3ef86190d377d5d36cf17eb5e4a4d28f88635e08adb49f6c00246c unknown_commands=0
2026-12-02 09:12:25 UTC  DONE  all conditions hold
2026-12-02 09:16:49 UTC  DONE  all conditions hold
```
