# How the run worked: Q29_08_29_213

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_08_29_213

Page: cote 29, scan 213. Written by tools/done.py from out/progress.log, 2026-12-03 14:25:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:19:33 UTC  PLACES  places=22 pictures=6 his=1 placed_by_map=27
2026-12-03 14:20:33 UTC  CROP  P01 P01_c01.jpg scan_box=220,61,487,144 size=700x218
2026-12-03 14:20:33 UTC  CROP  P03 P03_c01.jpg scan_box=305,329,377,380 size=700x496
2026-12-03 14:20:33 UTC  CROP  P04 P04_c01.jpg scan_box=309,401,376,465 size=700x669
2026-12-03 14:20:33 UTC  CROP  P05 P05_c01.jpg scan_box=303,463,374,519 size=700x552
2026-12-03 14:20:34 UTC  CROP  P06 P06_c01.jpg scan_box=300,503,376,585 size=649x700
2026-12-03 14:20:34 UTC  CROP  P09 P09_c01.jpg scan_box=339,770,414,844 size=700x691
2026-12-03 14:20:34 UTC  CROP  P11 P11_c01.jpg scan_box=1114,914,1414,994 size=700x187
2026-12-03 14:20:34 UTC  CROP  P12 P12_c01.jpg scan_box=354,1026,439,1110 size=700x692
2026-12-03 14:20:34 UTC  CROP  P14 P14_c01.jpg scan_box=680,1304,817,1395 size=700x465
2026-12-03 14:20:34 UTC  CROP  P16 P16_c01.jpg scan_box=176,1389,286,1479 size=700x573
2026-12-03 14:20:35 UTC  CROP  P17 P17_c01.jpg scan_box=344,1393,407,1472 size=558x700
2026-12-03 14:20:35 UTC  CROP  P18 P18_c01.jpg scan_box=581,1429,701,1522 size=700x542
2026-12-03 14:20:35 UTC  CROP  P19 P19_c01.jpg scan_box=667,1432,863,1535 size=700x368
2026-12-03 14:20:35 UTC  CROP  P20 P20_c01.jpg scan_box=287,1625,583,1718 size=700x220
2026-12-03 14:20:35 UTC  CROP  P21 P21_c01.jpg scan_box=1197,1633,1345,1713 size=700x378
2026-12-03 14:20:35 UTC  CROP  P24 P24_c01.jpg scan_box=1518,1703,1639,1783 size=700x463
2026-12-03 14:20:36 UTC  CROP  P25 P25_c01.jpg scan_box=510,1791,616,1852 size=700x403
2026-12-03 14:20:36 UTC  CROP  P26 P26_c01.jpg scan_box=1169,1892,1465,1986 size=700x222
2026-12-03 14:20:36 UTC  CROP  P26 P26_c02.jpg scan_box=1427,1903,1665,2007 size=700x306
2026-12-03 14:20:36 UTC  CROP  P28 P28_c01.jpg scan_box=1476,2000,1604,2075 size=700x410
2026-12-03 14:21:21 UTC  CROP  P21 P21_c02.jpg scan_box=1131,1635,1334,1707 size=700x248
2026-12-03 14:21:21 UTC  CROP  P26 P26_c03.jpg scan_box=306,1961,382,2028 size=700x617
2026-12-03 14:21:21 UTC  CROP  P27 P27_c01.jpg scan_box=743,1993,995,2047 size=700x150
2026-12-03 14:21:58 UTC  READINGS  places=22 letters=43 seen_sha256=b79f7f03fa0061630bcc307031b3789496e72d1611fb5a77af60fd2b9bde3b88
2026-12-03 14:24:20 UTC  CROP  P26 P26_c04.jpg scan_box=1511,1903,1687,2040 size=700x545 on=page.jpg
2026-12-03 14:25:29 UTC  APPLY  places=22 changed=9 page_sha256=e765b2055cde19164e7c1d08f75324606a928d860587e53a84e0235e2069f741 answers_sha256=d74cad9f266aa1e8e0aa00b6b4fa62428f0d8ca28d9a31ea8c533f4855ad4a2f unknown_commands=0
2026-12-03 14:25:29 UTC  DONE  all conditions hold
```
