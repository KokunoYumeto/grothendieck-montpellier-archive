# How the run worked: Q156x6_08_156-6_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_08_156-6_070

Page: cote 156-6, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 16 |
| open | 2 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 26 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: P01 (none (G01 x0.87)).

## The log

```
2026-12-03 11:50:29 UTC  PLACES  places=28 pictures=5 his=5 placed_by_map=34
2026-12-03 11:51:31 UTC  CROP  P02 P02_c01.jpg scan_box=1372,104,1434,178 size=586x700
2026-12-03 11:51:31 UTC  CROP  P03 P03_c01.jpg scan_box=250,225,386,285 size=700x309
2026-12-03 11:51:31 UTC  CROP  P04 P04_c01.jpg scan_box=1026,180,1115,269 size=700x700
2026-12-03 11:51:31 UTC  CROP  P05 P05_c01.jpg scan_box=1123,182,1251,274 size=700x503
2026-12-03 11:51:32 UTC  CROP  P06 P06_c01.jpg scan_box=1291,190,1378,263 size=700x587
2026-12-03 11:51:32 UTC  CROP  P08 P08_c01.jpg scan_box=1452,282,1523,357 size=663x700
2026-12-03 11:51:32 UTC  CROP  P09 P09_c01.jpg scan_box=432,374,771,509 size=700x279
2026-12-03 11:51:32 UTC  CROP  P11 P11_c01.jpg scan_box=788,483,1012,560 size=700x241
2026-12-03 11:51:32 UTC  CROP  P12 P12_c01.jpg scan_box=1166,472,1234,540 size=700x700
2026-12-03 11:51:32 UTC  CROP  P13 P13_c01.jpg scan_box=738,581,1043,678 size=700x223
2026-12-03 11:51:32 UTC  CROP  P13 P13_c02.jpg scan_box=1064,532,1230,604 size=700x304
2026-12-03 11:51:33 UTC  CROP  P14 P14_c01.jpg scan_box=1112,566,1528,663 size=700x163
2026-12-03 11:51:33 UTC  CROP  P15 P15_c01.jpg scan_box=456,711,1020,868 size=700x195
2026-12-03 11:51:33 UTC  CROP  P16 P16_c01.jpg scan_box=1075,918,1399,994 size=700x164
2026-12-03 11:51:33 UTC  CROP  P16 P16_c02.jpg scan_box=1156,680,1651,835 size=700x219
2026-12-03 11:51:33 UTC  CROP  P17 P17_c01.jpg scan_box=488,935,877,1308 size=700x671
2026-12-03 11:51:33 UTC  CROP  P17 P17_c02.jpg scan_box=18,1088,349,1313 size=700x476
2026-12-03 11:51:33 UTC  CROP  P17 P17_c03.jpg scan_box=1075,1008,1301,1116 size=700x335
2026-12-03 11:51:34 UTC  CROP  P18 P18_c01.jpg scan_box=771,1222,1450,1340 size=700x122
2026-12-03 11:51:34 UTC  CROP  P19 P19_c01.jpg scan_box=625,1378,887,1491 size=700x302
2026-12-03 11:51:34 UTC  CROP  P19 P19_c02.jpg scan_box=1096,1341,1258,1575 size=485x700
2026-12-03 11:51:34 UTC  CROP  P20 P20_c01.jpg scan_box=291,1658,388,1726 size=700x491
2026-12-03 11:51:34 UTC  CROP  P25 P25_c01.jpg scan_box=311,1738,571,1828 size=700x242
2026-12-03 11:51:34 UTC  CROP  P26 P26_c01.jpg scan_box=1045,1623,1412,1760 size=700x261
2026-12-03 11:51:35 UTC  CROP  P29 P29_c01.jpg scan_box=1398,1743,1648,1834 size=700x255
2026-12-03 11:51:35 UTC  CROP  P30 P30_c01.jpg scan_box=327,1925,426,2015 size=700x636
2026-12-03 11:51:35 UTC  CROP  P32 P32_c01.jpg scan_box=337,2203,822,2317 size=700x165
2026-12-03 11:51:35 UTC  CROP  P33 P33_c01.jpg scan_box=846,2177,1028,2273 size=700x369
2026-12-03 11:51:35 UTC  CROP  P35 P35_c01.jpg scan_box=1155,685,1667,854 size=700x231 on=G03
2026-12-03 11:52:56 UTC  READINGS  places=28 letters=51 seen_sha256=01046aab877e1e780b7e40067dde73666e6cb4efe32643b65d348dd05400a29c
2026-12-03 11:55:06 UTC  APPLY  places=28 changed=18 page_sha256=d466f3a6d4e7c2e868f81170276a215aef21144e904bf224007f3a74e1e29f14 answers_sha256=e93a5df29f66efd7daf994e8ae3261e8a83ca196bcec5e7d4244ebc55f02ed45 unknown_commands=0
2026-12-03 11:55:06 UTC  DONE  all conditions hold
2026-12-03 12:14:05 UTC  DONE  all conditions hold
```
