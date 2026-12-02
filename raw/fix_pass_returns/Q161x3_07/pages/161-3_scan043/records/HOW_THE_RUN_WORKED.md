# How the run worked: Q161x3_07_161-3_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_07_161-3_043

Page: cote 161-3, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 11 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 17 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 11 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 1 |
| kept, on a close-up | 16 |
| kept, without a close-up | 5 |

Changed without a close-up: P22 (none (G04 x1.00)).

## The log

```
2026-12-02 08:36:39 UTC  PLACES  places=37 pictures=8 his=0 placed_by_map=37
2026-12-02 08:38:17 UTC  CROP  P01 P01_c01.jpg scan_box=1173,41,1534,144 size=700x200 on=G01
2026-12-02 08:38:17 UTC  CROP  P03 P03_c01.jpg scan_box=293,181,426,307 size=700x663 on=G01
2026-12-02 08:38:17 UTC  CROP  P04 P04_c01.jpg scan_box=780,168,906,261 size=700x517 on=G01
2026-12-02 08:38:17 UTC  CROP  P05 P05_c01.jpg scan_box=1166,166,1354,242 size=700x283 on=G01
2026-12-02 08:38:18 UTC  CROP  P06 P06_c01.jpg scan_box=1515,172,1681,236 size=700x270 on=G01
2026-12-02 08:38:18 UTC  CROP  P09 P09_c01.jpg scan_box=343,353,1104,457 size=700x96 on=G01
2026-12-02 08:38:18 UTC  CROP  P09 P09_c02.jpg scan_box=613,458,909,544 size=700x203 on=G01
2026-12-02 08:38:18 UTC  CROP  P10 P10_c01.jpg scan_box=340,586,626,653 size=700x164 on=G02
2026-12-02 08:38:19 UTC  CROP  P11 P11_c01.jpg scan_box=916,594,1080,649 size=700x235 on=G02
2026-12-02 08:38:19 UTC  CROP  P13 P13_c01.jpg scan_box=1134,646,1564,713 size=700x109 on=G02
2026-12-02 08:38:19 UTC  CROP  P14 P14_c01.jpg scan_box=705,680,939,750 size=700x209 on=G02
2026-12-02 08:38:19 UTC  CROP  P15 P15_c01.jpg scan_box=1003,752,1252,829 size=700x216 on=G02
2026-12-02 08:38:19 UTC  CROP  X01 X01_c01.jpg scan_box=1253,765,1488,830 size=700x194 on=G03
2026-12-02 08:38:20 UTC  CROP  P17 P17_c01.jpg scan_box=369,895,568,967 size=700x253 on=G03
2026-12-02 08:38:21 UTC  CROP  P18 P18_c01.jpg scan_box=472,1277,659,1350 size=700x273 on=G04
2026-12-02 08:38:21 UTC  CROP  P19 P19_c01.jpg scan_box=655,1290,742,1345 size=700x443 on=G04
2026-12-02 08:38:21 UTC  CROP  P21 P21_c01.jpg scan_box=1329,1362,1541,1423 size=700x201 on=G04
2026-12-02 08:38:21 UTC  CROP  P23 P23_c01.jpg scan_box=1440,1372,1701,1461 size=700x239 on=G04
2026-12-02 08:38:21 UTC  CROP  P24 P24_c01.jpg scan_box=842,1499,1077,1567 size=700x203 on=G04
2026-12-02 08:38:22 UTC  CROP  P25 P25_c01.jpg scan_box=444,1574,593,1641 size=700x315 on=G05
2026-12-02 08:38:22 UTC  CROP  P26 P26_c01.jpg scan_box=1216,1579,1522,1698 size=700x272 on=G05
2026-12-02 08:38:22 UTC  CROP  P27 P27_c01.jpg scan_box=925,1702,1182,1767 size=700x177 on=G05
2026-12-02 08:38:22 UTC  CROP  P28 P28_c01.jpg scan_box=1137,1740,1390,1849 size=700x302 on=G06
2026-12-02 08:38:22 UTC  CROP  P29 P29_c01.jpg scan_box=476,1864,974,1927 size=700x89 on=G06
2026-12-02 08:38:23 UTC  CROP  P32 P32_c01.jpg scan_box=1231,1958,1466,2023 size=700x194 on=G06
2026-12-02 08:38:23 UTC  CROP  P33 P33_c01.jpg scan_box=1272,1992,1560,2060 size=700x165 on=G06
2026-12-02 08:38:23 UTC  CROP  P34 P34_c01.jpg scan_box=845,2057,993,2117 size=700x284 on=G07
2026-12-02 08:38:23 UTC  CROP  P37 P37_c01.jpg scan_box=1536,2139,1641,2204 size=700x433 on=G07
2026-12-02 08:38:24 UTC  CROP  P38 P38_c01.jpg scan_box=42,131,232,274 size=700x527 on=G01
2026-12-02 08:38:24 UTC  CROP  P39 P39_c01.jpg scan_box=1397,224,1683,401 size=700x433 on=G01
2026-12-02 08:38:24 UTC  CROP  P40 P40_c01.jpg scan_box=120,470,312,622 size=700x554 on=M01
2026-12-02 08:38:25 UTC  CROP  P41 P41_c01.jpg scan_box=45,603,385,890 size=700x591 on=M01
2026-12-02 08:39:27 UTC  CROP  P34 P34_c02.jpg scan_box=939,2055,1121,2116 size=700x235 on=G07
2026-12-02 08:39:27 UTC  CROP  P28 P28_c02.jpg scan_box=1104,1783,1342,1834 size=700x150 on=G05
2026-12-02 08:39:27 UTC  CROP  P15 P15_c02.jpg scan_box=493,760,773,824 size=700x160 on=G02
2026-12-02 08:39:27 UTC  CROP  P29 P29_c02.jpg scan_box=1365,1798,1692,1877 size=700x169 on=G06
2026-12-02 08:40:14 UTC  READINGS  places=37 letters=73 seen_sha256=886666f765dddc8b4100974fdcf7177786b2ba4b403c5bf4df6f62602b9bd277
2026-12-02 08:42:13 UTC  CROP  P31 P31_c01.jpg scan_box=448,1956,662,2017 size=700x200 on=G06
2026-12-02 08:42:13 UTC  CROP  X01 X01_c02.jpg scan_box=1443,1689,1662,1764 size=700x240 on=G06
2026-12-02 08:42:13 UTC  CROP  P39 P39_c02.jpg scan_box=1413,227,1677,319 size=700x244 on=G01
2026-12-02 08:42:13 UTC  CROP  P41 P41_c02.jpg scan_box=190,614,385,745 size=700x470 on=M01
2026-12-02 08:43:17 UTC  CROP  X01 X01_c03.jpg scan_box=1273,1687,1665,1769 size=700x146 on=G06
2026-12-02 08:43:17 UTC  CROP  P31 P31_c02.jpg scan_box=454,1944,805,2013 size=700x138 on=G07
2026-12-02 08:45:12 UTC  APPLY  places=37 changed=17 page_sha256=1bdf0caec6ca3a2d25ed49c91c1f65bf54c85f4e192b906649acd2be82672362 answers_sha256=970c3e5f25fc23fef3aa8ed21a2de576b373ca6011b5149cdf5717962b3c01fb unknown_commands=0
2026-12-02 08:45:13 UTC  DONE  all conditions hold
2026-12-02 08:55:18 UTC  DONE  all conditions hold
```
