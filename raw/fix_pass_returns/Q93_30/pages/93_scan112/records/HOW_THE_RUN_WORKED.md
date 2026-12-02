# How the run worked: Q93_30_93_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_30_93_112

Page: cote 93, scan 112. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 50 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 58 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

50 places listed.

| by choice | places |
|---|---|
| a letter | 28 |
| mine | 7 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 8 |
| SKELETON | 10 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 33 |
| low | 6 |
| medium | 11 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 35 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:11 UTC  PLACES  places=50 pictures=7 his=0 placed_by_map=64
2026-12-02 08:23:16 UTC  CROP  P03 P03_c01.jpg scan_box=1076,19,1402,103 size=700x180
2026-12-02 08:23:16 UTC  CROP  P05 P05_c01.jpg scan_box=559,81,1108,139 size=700x74
2026-12-02 08:23:16 UTC  CROP  P05 P05_c02.jpg scan_box=1100,85,1514,134 size=700x83
2026-12-02 08:23:16 UTC  CROP  P06 P06_c01.jpg scan_box=856,129,1120,169 size=700x106
2026-12-02 08:23:16 UTC  CROP  P07 P07_c01.jpg scan_box=288,191,884,258 size=700x79
2026-12-02 08:23:16 UTC  CROP  P09 P09_c01.jpg scan_box=718,305,856,358 size=700x269
2026-12-02 08:23:17 UTC  CROP  P10 P10_c01.jpg scan_box=384,379,805,457 size=700x130 on=G02
2026-12-02 08:23:17 UTC  CROP  P13 P13_c01.jpg scan_box=826,458,1067,519 size=700x177
2026-12-02 08:23:17 UTC  CROP  P14 P14_c01.jpg scan_box=1110,404,1476,473 size=700x132
2026-12-02 08:23:17 UTC  CROP  P15 P15_c01.jpg scan_box=591,506,1345,575 size=700x64
2026-12-02 08:23:17 UTC  CROP  P16 P16_c01.jpg scan_box=538,602,641,668 size=700x449
2026-12-02 08:23:17 UTC  CROP  P17 P17_c01.jpg scan_box=917,605,975,658 size=700x640
2026-12-02 08:23:18 UTC  CROP  P18 P18_c01.jpg scan_box=547,675,706,751 size=700x335
2026-12-02 08:23:18 UTC  CROP  P19 P19_c01.jpg scan_box=924,670,1149,734 size=700x199
2026-12-02 08:23:18 UTC  CROP  P20 P20_c01.jpg scan_box=1188,674,1330,753 size=700x389
2026-12-02 08:23:18 UTC  CROP  P23 P23_c01.jpg scan_box=1247,717,1334,778 size=700x491
2026-12-02 08:23:18 UTC  CROP  P24 P24_c01.jpg scan_box=1328,714,1488,780 size=700x289
2026-12-02 08:23:18 UTC  CROP  P25 P25_c01.jpg scan_box=295,800,540,855 size=700x157
2026-12-02 08:23:19 UTC  CROP  P26 P26_c01.jpg scan_box=926,776,1214,848 size=700x175
2026-12-02 08:23:19 UTC  CROP  P27 P27_c01.jpg scan_box=1220,771,1508,838 size=700x163
2026-12-02 08:23:19 UTC  CROP  P28 P28_c01.jpg scan_box=296,828,950,906 size=700x83
2026-12-02 08:23:19 UTC  CROP  P29 P29_c01.jpg scan_box=613,873,1128,911 size=700x52
2026-12-02 08:23:19 UTC  CROP  P31 P31_c01.jpg scan_box=919,904,1506,983 size=700x94
2026-12-02 08:23:20 UTC  CROP  P32 P32_c01.jpg scan_box=852,965,1164,1059 size=700x211
2026-12-02 08:23:20 UTC  CROP  P33 P33_c01.jpg scan_box=1040,961,1180,1045 size=700x420
2026-12-02 08:23:20 UTC  CROP  P35 P35_c01.jpg scan_box=663,1043,985,1115 size=700x157
2026-12-02 08:23:20 UTC  CROP  P36 P36_c01.jpg scan_box=1184,1047,1378,1105 size=700x209
2026-12-02 08:23:21 UTC  CROP  P37 P37_c01.jpg scan_box=681,1146,1028,1205 size=700x119
2026-12-02 08:23:21 UTC  CROP  P39 P39_c01.jpg scan_box=321,1211,1161,1286 size=700x62
2026-12-02 08:23:21 UTC  CROP  P40 P40_c01.jpg scan_box=1175,1219,1401,1278 size=700x183
2026-12-02 08:23:21 UTC  CROP  P42 P42_c01.jpg scan_box=1236,1298,1492,1372 size=700x202
2026-12-02 08:23:21 UTC  CROP  P44 P44_c01.jpg scan_box=295,1447,390,1529 size=700x604
2026-12-02 08:23:22 UTC  CROP  P46 P46_c01.jpg scan_box=1148,1455,1498,1508 size=700x106
2026-12-02 08:23:22 UTC  CROP  P47 P47_c01.jpg scan_box=682,1502,793,1587 size=700x536
2026-12-02 08:23:22 UTC  CROP  P48 P48_c01.jpg scan_box=1232,1517,1320,1569 size=700x414
2026-12-02 08:23:22 UTC  CROP  P49 P49_c01.jpg scan_box=839,1570,1169,1651 size=700x172
2026-12-02 08:23:22 UTC  CROP  P51 P51_c01.jpg scan_box=506,1653,1121,1732 size=700x90
2026-12-02 08:23:22 UTC  CROP  P53 P53_c01.jpg scan_box=818,1730,1063,1803 size=700x209
2026-12-02 08:23:23 UTC  CROP  P54 P54_c01.jpg scan_box=1085,1727,1207,1789 size=700x356
2026-12-02 08:23:23 UTC  CROP  P55 P55_c01.jpg scan_box=489,1793,853,1851 size=700x112
2026-12-02 08:23:23 UTC  CROP  P56 P56_c01.jpg scan_box=871,1781,1378,1848 size=700x93
2026-12-02 08:23:23 UTC  CROP  P57 P57_c01.jpg scan_box=284,1855,892,1921 size=700x76
2026-12-02 08:23:23 UTC  CROP  P58 P58_c01.jpg scan_box=299,1936,369,1982 size=700x460
2026-12-02 08:23:23 UTC  CROP  P59 P59_c01.jpg scan_box=304,1938,434,1984 size=700x248
2026-12-02 08:23:24 UTC  CROP  P60 P60_c01.jpg scan_box=547,1917,793,1982 size=700x185
2026-12-02 08:23:24 UTC  CROP  P61 P61_c01.jpg scan_box=831,1927,899,1981 size=700x556
2026-12-02 08:23:24 UTC  CROP  P62 P62_c01.jpg scan_box=966,1925,1084,1984 size=700x350
2026-12-02 08:23:24 UTC  CROP  P63 P63_c01.jpg scan_box=559,1975,1003,2142 size=700x263
2026-12-02 08:23:24 UTC  CROP  P64 P64_c01.jpg scan_box=1009,2133,1219,2208 size=700x250
2026-12-02 08:24:15 UTC  CROP  P13 P13_c02.jpg scan_box=820,432,1031,509 size=700x255 on=G01
2026-12-02 08:24:15 UTC  CROP  P23 P23_c02.jpg scan_box=1270,714,1364,771 size=700x424
2026-12-02 08:24:15 UTC  CROP  P29 P29_c02.jpg scan_box=1294,815,1510,874 size=700x191
2026-12-02 08:24:15 UTC  CROP  P39 P39_c02.jpg scan_box=496,1212,598,1283 size=700x487
2026-12-02 08:24:15 UTC  CROP  P65 P65_c01.jpg scan_box=1322,496,1507,606 size=700x416 on=G02
2026-12-02 08:24:16 UTC  CROP  P66 P66_c01.jpg scan_box=300,1177,909,1235 size=700x67 on=G04
2026-12-02 08:24:16 UTC  CROP  P66 P66_c02.jpg scan_box=877,1178,1472,1236 size=700x68 on=G04
2026-12-02 08:24:16 UTC  CROP  P63 P63_c02.jpg scan_box=1165,1967,1310,2044 size=700x372 on=G06
2026-12-02 08:24:16 UTC  CROP  P15 P15_c02.jpg scan_box=451,465,1272,546 size=700x69 on=G02
2026-12-02 08:26:06 UTC  READINGS  places=50 letters=98 seen_sha256=71ccb6b9e47704890431ddb10228836bb995955c26a25e36a4de485292dbeba3
2026-12-02 08:34:05 UTC  CROP  X01 X01_c01.jpg scan_box=977,1444,1507,1509 size=700x86 on=G05
2026-12-02 08:36:30 UTC  APPLY  places=50 changed=16 page_sha256=4b39495729ba959dc9c0f2093cebc278eccbdd7b2fcc39e167b391da138864f4 answers_sha256=6b72420f265a0c2e14c5e843d7b7a7ce4fae100174d0cd220d066b353dfa7f03 unknown_commands=0
2026-12-02 08:36:30 UTC  DONE  all conditions hold
2026-12-02 08:58:11 UTC  DONE  all conditions hold
2026-12-02 09:02:31 UTC  APPLY  places=50 changed=16 page_sha256=bb884ae4a33f8802d2f4d6951ec4b9d50f403750c2d77e2ee2257db52384d76c answers_sha256=f2e10ab183f0d98cf15347a536f99740fcc42044ddce73c74ec7b68d2d8f38cb unknown_commands=0
2026-12-02 09:02:31 UTC  DONE  all conditions hold
2026-12-02 09:02:32 UTC  DONE  all conditions hold
```
