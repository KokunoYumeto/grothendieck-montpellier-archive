# How the run worked: Q18_07_18_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_07_18_061

Page: cote 18, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 7 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:36:45 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=31
2026-12-02 08:38:08 UTC  CROP  P02 P02_c01.jpg scan_box=613,209,973,293 size=700x163
2026-12-02 08:38:08 UTC  CROP  P02 P02_c02.jpg scan_box=973,168,1260,261 size=700x227
2026-12-02 08:38:08 UTC  CROP  P03 P03_c01.jpg scan_box=1381,192,1490,300 size=700x694
2026-12-02 08:38:09 UTC  CROP  P04 P04_c01.jpg scan_box=312,320,557,404 size=700x240
2026-12-02 08:38:09 UTC  CROP  P05 P05_c01.jpg scan_box=1209,307,1310,387 size=700x554
2026-12-02 08:38:09 UTC  CROP  P06 P06_c01.jpg scan_box=1346,316,1416,387 size=690x700
2026-12-02 08:38:09 UTC  CROP  P07 P07_c01.jpg scan_box=1147,407,1294,508 size=700x481
2026-12-02 08:38:10 UTC  CROP  P08 P08_c01.jpg scan_box=1428,381,1603,497 size=700x464
2026-12-02 08:38:10 UTC  CROP  P09 P09_c01.jpg scan_box=975,542,1100,612 size=700x392
2026-12-02 08:38:10 UTC  CROP  P11 P11_c01.jpg scan_box=421,662,508,731 size=700x555
2026-12-02 08:38:10 UTC  CROP  P12 P12_c01.jpg scan_box=1118,614,1471,691 size=700x153
2026-12-02 08:38:10 UTC  CROP  P12 P12_c02.jpg scan_box=283,777,398,846 size=700x420
2026-12-02 08:38:11 UTC  CROP  P14 P14_c01.jpg scan_box=1218,703,1611,758 size=700x98
2026-12-02 08:38:11 UTC  CROP  P15 P15_c01.jpg scan_box=328,938,553,993 size=700x171
2026-12-02 08:38:11 UTC  CROP  P16 P16_c01.jpg scan_box=643,969,768,1077 size=700x605
2026-12-02 08:38:11 UTC  CROP  P16 P16_c02.jpg scan_box=848,1059,1072,1140 size=700x253
2026-12-02 08:38:12 UTC  CROP  P17 P17_c01.jpg scan_box=1435,1265,1667,1358 size=700x281
2026-12-02 08:38:12 UTC  CROP  P18 P18_c01.jpg scan_box=663,1395,767,1470 size=700x505
2026-12-02 08:38:12 UTC  CROP  P19 P19_c01.jpg scan_box=1157,1366,1312,1442 size=700x343
2026-12-02 08:38:12 UTC  CROP  P20 P20_c01.jpg scan_box=734,1506,876,1583 size=700x380
2026-12-02 08:38:12 UTC  CROP  P22 P22_c01.jpg scan_box=515,1626,756,1700 size=700x215
2026-12-02 08:38:13 UTC  CROP  P25 P25_c01.jpg scan_box=734,1721,1195,1839 size=700x179
2026-12-02 08:38:13 UTC  CROP  P25 P25_c02.jpg scan_box=1367,1656,1620,1740 size=700x232
2026-12-02 08:38:13 UTC  CROP  P26 P26_c01.jpg scan_box=648,1828,1068,1948 size=700x200
2026-12-02 08:38:13 UTC  CROP  P29 P29_c01.jpg scan_box=1429,1814,1628,1907 size=700x327
2026-12-02 08:38:13 UTC  CROP  P30 P30_c01.jpg scan_box=342,1971,510,2044 size=700x304
2026-12-02 08:38:14 UTC  CROP  P31 P31_c01.jpg scan_box=772,1934,984,2019 size=700x281
2026-12-02 08:38:14 UTC  CROP  P32 P32_c01.jpg scan_box=30,1908,194,1999 size=700x388 on=page.jpg
2026-12-02 08:38:14 UTC  CROP  P33 P33_c01.jpg scan_box=103,273,545,351 size=700x124 on=G01
2026-12-02 08:38:14 UTC  CROP  P33 P33_c02.jpg scan_box=536,256,987,341 size=700x132 on=G01
2026-12-02 08:40:22 UTC  READINGS  places=29 letters=54 seen_sha256=d94cb38003eda9749407211f6b3911d1bc6dbc106c3faca3ae4749943e69df58
2026-12-02 08:40:55 UTC  CROP  P32 P32_c02.jpg scan_box=106,264,545,351 size=700x139 on=G01
2026-12-02 08:40:56 UTC  CROP  P33 P33_c03.jpg scan_box=30,1908,194,1999 size=700x388 on=page.jpg
2026-12-02 08:40:56 UTC  CROP  X01 X01_c01.jpg scan_box=1059,317,1174,401 size=700x511 on=G01
2026-12-02 08:40:56 UTC  CROP  X02 X02_c01.jpg scan_box=535,432,674,509 size=700x388 on=G01
2026-12-02 08:42:07 UTC  CROP  P25 P25_c03.jpg scan_box=870,1672,1391,1752 size=700x107
2026-12-02 08:44:58 UTC  APPLY  places=29 changed=20 page_sha256=c3ab7c6a69f1662e2644125e0e870208a7a36ceda4fe5ae9189e67f516226b36 answers_sha256=60cd7278d8b8d1f2292be36947dd8e49be3e9efd41ee32e2bce51fb37a25b9b0 unknown_commands=0
2026-12-02 08:44:58 UTC  DONE  all conditions hold
2026-12-02 08:47:53 UTC  APPLY  places=29 changed=20 page_sha256=c3ab7c6a69f1662e2644125e0e870208a7a36ceda4fe5ae9189e67f516226b36 answers_sha256=d2bcd85be42f84f354058b3b097893710a23d897b87b0d47f504ba00bd41227c unknown_commands=0
2026-12-02 08:47:53 UTC  DONE  all conditions hold
2026-12-02 08:51:20 UTC  DONE  all conditions hold
2026-12-02 08:55:05 UTC  DONE  all conditions hold
```
