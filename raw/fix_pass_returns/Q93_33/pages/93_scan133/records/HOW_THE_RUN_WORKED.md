# How the run worked: Q93_33_93_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_33_93_133

Page: cote 93, scan 133. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: P05 (none (G01 x1.00)), P10 (none (G02 x1.00)).

## The log

```
2026-12-02 09:25:10 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=26
2026-12-02 09:26:06 UTC  CROP  P01 P01_c01.jpg scan_box=707,128,1121,201 size=700x123
2026-12-02 09:26:06 UTC  CROP  P03 P03_c01.jpg scan_box=571,387,669,444 size=700x407
2026-12-02 09:26:06 UTC  CROP  P04 P04_c01.jpg scan_box=1062,451,1163,515 size=700x444
2026-12-02 09:26:06 UTC  CROP  P06 P06_c01.jpg scan_box=961,584,1320,655 size=700x138
2026-12-02 09:26:06 UTC  CROP  P07 P07_c01.jpg scan_box=388,757,799,914 size=700x267 on=page.jpg
2026-12-02 09:26:07 UTC  CROP  P07 P07_c02.jpg scan_box=743,749,1205,900 size=700x229 on=page.jpg
2026-12-02 09:26:07 UTC  CROP  P14 P14_c01.jpg scan_box=457,1452,788,1555 size=700x218 on=page.jpg
2026-12-02 09:26:07 UTC  CROP  P15 P15_c01.jpg scan_box=719,1458,878,1539 size=700x357 on=G04
2026-12-02 09:26:07 UTC  CROP  P15 P15_c02.jpg scan_box=1074,1579,1307,1649 size=700x210 on=G04
2026-12-02 09:26:07 UTC  CROP  P16 P16_c01.jpg scan_box=514,1653,770,1698 size=700x123
2026-12-02 09:26:07 UTC  CROP  P17 P17_c01.jpg scan_box=901,1639,1014,1696 size=700x353
2026-12-02 09:26:07 UTC  CROP  P18 P18_c01.jpg scan_box=706,1717,799,1787 size=700x527 on=G05
2026-12-02 09:26:08 UTC  CROP  P19 P19_c01.jpg scan_box=816,1715,1028,1785 size=700x231 on=G05
2026-12-02 09:26:08 UTC  CROP  P20 P20_c01.jpg scan_box=235,1780,319,1844 size=700x533 on=G05
2026-12-02 09:26:08 UTC  CROP  P22 P22_c01.jpg scan_box=751,1925,934,1995 size=700x268
2026-12-02 09:26:08 UTC  CROP  P23 P23_c01.jpg scan_box=714,2009,1137,2090 size=700x134
2026-12-02 09:26:08 UTC  CROP  P24 P24_c01.jpg scan_box=490,2084,645,2151 size=700x303
2026-12-02 09:26:08 UTC  CROP  P25 P25_c01.jpg scan_box=833,2081,936,2144 size=700x428
2026-12-02 09:26:08 UTC  CROP  P26 P26_c01.jpg scan_box=1095,2059,1429,2165 size=700x222 on=page.jpg
2026-12-02 09:27:18 UTC  CROP  P16 P16_c02.jpg scan_box=487,1627,931,1716 size=700x140 on=page.jpg
2026-12-02 09:27:56 UTC  READINGS  places=17 letters=33 seen_sha256=dc1c7bf5d6dc4c60f5c7bdba4f5242ddd89946789f615106579bf0088b70596c
2026-12-02 09:30:27 UTC  CROP  X01 X01_c01.jpg scan_box=704,127,1114,198 size=700x121 on=G01
2026-12-02 09:30:27 UTC  CROP  X02 X02_c01.jpg scan_box=570,1454,1031,1565 size=700x169 on=G04
2026-12-02 09:30:27 UTC  CROP  X03 X03_c01.jpg scan_box=223,1635,517,1708 size=700x174 on=page.jpg
2026-12-02 09:30:27 UTC  CROP  X04 X04_c01.jpg scan_box=663,1624,967,1712 size=700x203 on=page.jpg
2026-12-02 09:30:27 UTC  CROP  X05 X05_c01.jpg scan_box=1074,1579,1307,1649 size=700x210 on=G04
2026-12-02 09:30:28 UTC  CROP  X06 X06_c01.jpg scan_box=1127,1245,1327,1309 size=700x224 on=G04
2026-12-02 09:30:28 UTC  CROP  X07 X07_c01.jpg scan_box=1102,1315,1292,1396 size=700x298 on=G04
2026-12-02 09:32:24 UTC  APPLY  places=17 changed=19 page_sha256=eafca68b377cda8c2534ae46ecb21cc791f3b77c6387b90485e3d2e7a17037e6 answers_sha256=ea89eacf76d6caa302a8e2c1984caa8a1012faf42be931d6ef4c1fc1d9c9a489 unknown_commands=0
2026-12-02 09:32:24 UTC  DONE  all conditions hold
2026-12-02 09:43:39 UTC  CROP  X09 X09_c01.jpg scan_box=253,1711,517,1795 size=700x223 on=G05
2026-12-02 09:44:52 UTC  CROP  X10 X10_c01.jpg scan_box=996,1620,1447,1716 size=700x149 on=page.jpg
2026-12-02 09:45:57 UTC  APPLY  places=17 changed=20 page_sha256=67d09c6a8a5de0a25963f2efede380cb613259df0f0ea8f46ad92b92da44bb6c answers_sha256=ea89eacf76d6caa302a8e2c1984caa8a1012faf42be931d6ef4c1fc1d9c9a489 unknown_commands=0
2026-12-02 09:45:57 UTC  DONE  all conditions hold
2026-12-02 09:48:26 UTC  DONE  all conditions hold
```
