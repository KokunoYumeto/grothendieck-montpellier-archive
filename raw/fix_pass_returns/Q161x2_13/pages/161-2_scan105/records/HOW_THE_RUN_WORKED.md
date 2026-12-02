# How the run worked: Q161x2_13_161-2_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_13_161-2_105

Page: cote 161-2, scan 105. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 42 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 50 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

42 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 6 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 31 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 30 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:16 UTC  PLACES  places=42 pictures=9 his=0 placed_by_map=45
2026-12-02 08:37:51 UTC  CROP  P01 P01_c01.jpg scan_box=736,168,832,244 size=700x554
2026-12-02 08:37:51 UTC  CROP  P02 P02_c01.jpg scan_box=1019,144,1402,243 size=700x181
2026-12-02 08:37:52 UTC  CROP  P03 P03_c01.jpg scan_box=693,222,1070,294 size=700x134
2026-12-02 08:37:52 UTC  CROP  P04 P04_c01.jpg scan_box=688,283,932,342 size=700x169
2026-12-02 08:37:52 UTC  CROP  P05 P05_c01.jpg scan_box=622,385,1056,438 size=700x85
2026-12-02 08:37:52 UTC  CROP  P06 P06_c01.jpg scan_box=342,394,396,459 size=582x700
2026-12-02 08:37:52 UTC  CROP  P07 P07_c01.jpg scan_box=576,407,693,489 size=700x491
2026-12-02 08:37:52 UTC  CROP  P08 P08_c01.jpg scan_box=1262,415,1556,495 size=700x190
2026-12-02 08:37:53 UTC  CROP  P09 P09_c01.jpg scan_box=1291,347,1500,449 size=700x342
2026-12-02 08:37:53 UTC  CROP  P11 P11_c01.jpg scan_box=698,500,813,550 size=700x304
2026-12-02 08:37:53 UTC  CROP  P12 P12_c01.jpg scan_box=196,545,497,609 size=700x149
2026-12-02 08:37:53 UTC  CROP  P14 P14_c01.jpg scan_box=715,603,1037,773 size=700x370
2026-12-02 08:37:53 UTC  CROP  P16 P16_c01.jpg scan_box=924,846,1000,896 size=700x461
2026-12-02 08:37:54 UTC  CROP  P20 P20_c01.jpg scan_box=599,883,668,956 size=662x700
2026-12-02 08:37:54 UTC  CROP  P22 P22_c01.jpg scan_box=1170,955,1329,1029 size=700x326
2026-12-02 08:37:54 UTC  CROP  P23 P23_c01.jpg scan_box=1243,1033,1421,1089 size=700x220
2026-12-02 08:37:54 UTC  CROP  P24 P24_c01.jpg scan_box=1174,1108,1294,1163 size=700x321
2026-12-02 08:37:54 UTC  CROP  P25 P25_c01.jpg scan_box=272,1141,916,1200 size=700x64
2026-12-02 08:37:54 UTC  CROP  P25 P25_c02.jpg scan_box=1032,1131,1700,1202 size=700x74
2026-12-02 08:37:54 UTC  CROP  P27 P27_c01.jpg scan_box=656,1252,990,1330 size=700x163
2026-12-02 08:37:55 UTC  CROP  P28 P28_c01.jpg scan_box=527,1338,660,1393 size=700x289
2026-12-02 08:37:55 UTC  CROP  P29 P29_c01.jpg scan_box=619,1398,955,1564 size=700x346
2026-12-02 08:38:40 UTC  CROP  P30 P30_c01.jpg scan_box=1425,1419,1695,1553 size=700x347
2026-12-02 08:38:40 UTC  CROP  P31 P31_c01.jpg scan_box=583,1553,1129,1647 size=700x121
2026-12-02 08:38:40 UTC  CROP  P32 P32_c01.jpg scan_box=1115,1554,1669,1649 size=700x120
2026-12-02 08:38:40 UTC  CROP  P33 P33_c01.jpg scan_box=678,1626,1686,1701 size=700x52
2026-12-02 08:38:40 UTC  CROP  P34 P34_c01.jpg scan_box=1345,1624,1659,1709 size=700x189
2026-12-02 08:38:40 UTC  CROP  P35 P35_c01.jpg scan_box=242,1692,995,1746 size=700x50
2026-12-02 08:38:41 UTC  CROP  P37 P37_c01.jpg scan_box=1357,1718,1453,1796 size=700x569
2026-12-02 08:38:41 UTC  CROP  P38 P38_c01.jpg scan_box=780,1791,967,1840 size=700x183
2026-12-02 08:38:41 UTC  CROP  P39 P39_c01.jpg scan_box=573,1828,1148,1893 size=700x79
2026-12-02 08:38:41 UTC  CROP  P40 P40_c01.jpg scan_box=226,1892,360,1953 size=700x319
2026-12-02 08:38:41 UTC  CROP  P41 P41_c01.jpg scan_box=651,1888,824,1938 size=700x202
2026-12-02 08:38:41 UTC  CROP  P44 P44_c01.jpg scan_box=1311,2033,1666,2105 size=700x142
2026-12-02 08:38:42 UTC  CROP  P45 P45_c01.jpg scan_box=1329,2127,1600,2208 size=700x209
2026-12-02 08:38:42 UTC  CROP  P46 P46_c01.jpg scan_box=32,232,218,353 size=700x455 on=G01
2026-12-02 08:38:42 UTC  CROP  P47 P47_c01.jpg scan_box=18,1104,249,1379 size=588x700
2026-12-02 08:38:42 UTC  CROP  P48 P48_c01.jpg scan_box=15,1372,534,1544 size=700x232
2026-12-02 08:38:42 UTC  CROP  P49 P49_c01.jpg scan_box=14,1522,525,1665 size=700x196
2026-12-02 08:38:42 UTC  CROP  P50 P50_c01.jpg scan_box=18,1660,232,1926 size=563x700
2026-12-02 08:38:43 UTC  CROP  P51 P51_c01.jpg scan_box=18,1950,204,2129 size=700x674
2026-12-02 08:38:43 UTC  CROP  P24 P24_c02.jpg scan_box=1075,1107,1284,1161 size=700x181 on=G04
2026-12-02 08:38:43 UTC  CROP  P27 P27_c02.jpg scan_box=1175,1252,1650,1346 size=700x139
2026-12-02 08:38:43 UTC  CROP  P25 P25_c03.jpg scan_box=1274,1107,1686,1162 size=700x93
2026-12-02 08:39:56 UTC  CROP  P48 P48_c02.jpg scan_box=8,1372,543,1677 size=700x399
2026-12-02 08:39:56 UTC  CROP  P47 P47_c02.jpg scan_box=4,1212,240,1414 size=700x599
2026-12-02 08:39:56 UTC  CROP  P49 P49_c02.jpg scan_box=401,1459,554,1569 size=700x503
2026-12-02 08:39:56 UTC  CROP  P42 P42_c01.jpg scan_box=671,1930,847,1994 size=700x255
2026-12-02 08:39:56 UTC  CROP  P45 P45_c02.jpg scan_box=692,2126,1333,2205 size=700x86
2026-12-02 08:39:56 UTC  CROP  P34 P34_c02.jpg scan_box=1323,1675,1641,1731 size=700x123 on=G07
2026-12-02 08:42:17 UTC  READINGS  places=42 letters=82 seen_sha256=aa591750dec9507cfc53eb9929ce6a8ae7db95cb436f2901b5f3a3ee29b65198
2026-12-02 08:43:56 UTC  CROP  P48 P48_c03.jpg scan_box=4,1104,240,1406 size=547x700 on=M01
2026-12-02 08:46:28 UTC  APPLY  places=42 changed=11 page_sha256=f576a28ed90d8191e8059d6f25153c004e910d9df0a968e9e92beb6b09bfccf1 answers_sha256=76f4d5eb3eecb9271ee018d8d6e51f3d0fffcd431b263897bbf8d1d6346f128c unknown_commands=0
2026-12-02 08:46:28 UTC  DONE  all conditions hold
2026-12-02 08:53:09 UTC  APPLY  places=42 changed=11 page_sha256=89bb64650f0ead5f403bfcd293c0e4639eee86e064fc47144c1568fb0c0ef720 answers_sha256=60849baff2f7bd3ea8811e2768054c1c7a8e88225c1ce0eda3ec531e722cabb0 unknown_commands=0
2026-12-02 08:53:09 UTC  DONE  all conditions hold
2026-12-02 09:04:25 UTC  DONE  all conditions hold
```
