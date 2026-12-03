# How the run worked: Q157x5a_16_157-5_605

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_16_157-5_605

Page: cote 157-5, scan 605. Written by tools/done.py from out/progress.log, 2026-12-03 15:16:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:11:09 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=30
2026-12-03 15:12:43 UTC  CROP  P01 P01_c01.jpg scan_box=501,139,744,228 size=700x256
2026-12-03 15:12:44 UTC  CROP  P03 P03_c01.jpg scan_box=1294,215,1543,279 size=700x180
2026-12-03 15:12:44 UTC  CROP  P05 P05_c01.jpg scan_box=660,316,827,381 size=700x272
2026-12-03 15:12:44 UTC  CROP  P08 P08_c01.jpg scan_box=584,476,738,547 size=700x323
2026-12-03 15:12:45 UTC  CROP  P09 P09_c01.jpg scan_box=1390,541,1667,633 size=700x232
2026-12-03 15:12:45 UTC  CROP  P11 P11_c01.jpg scan_box=813,639,951,731 size=700x467
2026-12-03 15:12:45 UTC  CROP  P13 P13_c01.jpg scan_box=369,883,919,1030 size=700x187
2026-12-03 15:12:46 UTC  CROP  P17 P17_c01.jpg scan_box=273,1270,407,1363 size=700x486
2026-12-03 15:12:46 UTC  CROP  P18 P18_c01.jpg scan_box=578,1293,709,1368 size=700x401
2026-12-03 15:12:46 UTC  CROP  P19 P19_c01.jpg scan_box=1137,1257,1222,1326 size=700x568
2026-12-03 15:12:47 UTC  CROP  P20 P20_c01.jpg scan_box=753,1378,1009,1451 size=700x200
2026-12-03 15:12:47 UTC  CROP  P23 P23_c01.jpg scan_box=663,1824,807,1886 size=700x301
2026-12-03 15:12:47 UTC  CROP  P26 P26_c01.jpg scan_box=525,2112,658,2223 size=700x584
2026-12-03 15:12:47 UTC  CROP  P28 P28_c01.jpg scan_box=1531,2160,1654,2265 size=700x598
2026-12-03 15:12:48 UTC  CROP  P29 P29_c01.jpg scan_box=267,2229,635,2337 size=700x205 on=page.jpg
2026-12-03 15:12:48 UTC  CROP  P31 P31_c01.jpg scan_box=27,1194,283,1534 size=527x700 on=page.jpg
2026-12-03 15:13:27 UTC  CROP  P29 P29_c02.jpg scan_box=267,2293,611,2361 size=700x138 on=page.jpg
2026-12-03 15:14:06 UTC  READINGS  places=16 letters=16 seen_sha256=76f5ed5fc4c42cb7f41fe5dd0548147be4d9313b4938cd1d1de8a4e0a3d2a635
2026-12-03 15:15:15 UTC  CROP  X01 X01_c01.jpg scan_box=1233,1240,1583,1328 size=700x176 on=G03
2026-12-03 15:16:36 UTC  APPLY  places=16 changed=11 page_sha256=77d63006bb4ee37046934ca09551c690224bd36644b23d2ecc3ea84269d8dddb answers_sha256=8c9c015bea2e41c8959f9ea87115af160107d98233c3ba0b9d1e6633748f148a unknown_commands=0
2026-12-03 15:16:36 UTC  DONE  all conditions hold
```
