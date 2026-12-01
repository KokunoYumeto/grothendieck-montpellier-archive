# How the run worked: FIXA14_43_173

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA14_43_173

Page: cote 43, scan 173. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:05:24 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=13
2026-12-01 11:05:51 UTC  CROP  P01 P01_c01.jpg scan_box=146,41,247,127 size=700x596
2026-12-01 11:05:51 UTC  CROP  P01 P01_c02.jpg scan_box=472,37,565,135 size=664x700
2026-12-01 11:05:52 UTC  CROP  P01 P01_c03.jpg scan_box=596,37,748,135 size=700x451
2026-12-01 11:05:52 UTC  CROP  P01 P01_c04.jpg scan_box=750,44,977,140 size=700x296
2026-12-01 11:05:53 UTC  CROP  P01 P01_c05.jpg scan_box=1046,48,1156,134 size=700x547
2026-12-01 11:05:53 UTC  CROP  P01 P01_c06.jpg scan_box=1803,140,2111,261 size=700x275
2026-12-01 11:05:53 UTC  CROP  P02 P02_c01.jpg scan_box=1070,238,1154,298 size=700x500
2026-12-01 11:05:54 UTC  CROP  P02 P02_c02.jpg scan_box=496,214,948,291 size=700x119
2026-12-01 11:06:09 UTC  CROP  P02 P02_c03.jpg scan_box=125,375,269,457 size=700x399
2026-12-01 11:06:09 UTC  CROP  P03 P03_c01.jpg scan_box=462,454,833,555 size=700x191
2026-12-01 11:06:09 UTC  CROP  P04 P04_c01.jpg scan_box=325,568,416,653 size=700x654
2026-12-01 11:06:10 UTC  CROP  P05 P05_c01.jpg scan_box=491,534,804,589 size=700x123
2026-12-01 11:06:10 UTC  CROP  P05 P05_c02.jpg scan_box=786,533,1031,588 size=700x157
2026-12-01 11:06:10 UTC  CROP  P06 P06_c01.jpg scan_box=1137,350,1291,432 size=700x373
2026-12-01 11:06:11 UTC  CROP  P06 P06_c02.jpg scan_box=1519,332,1870,434 size=700x203
2026-12-01 11:06:11 UTC  CROP  P07 P07_c01.jpg scan_box=1155,442,1393,529 size=700x256
2026-12-01 11:06:23 UTC  CROP  P08 P08_c01.jpg scan_box=1481,440,1746,515 size=700x198
2026-12-01 11:06:24 UTC  CROP  P08 P08_c02.jpg scan_box=1763,409,2015,529 size=700x333
2026-12-01 11:06:24 UTC  CROP  P09 P09_c01.jpg scan_box=1932,691,2126,789 size=700x354 on=G02
2026-12-01 11:06:25 UTC  CROP  P10 P10_c01.jpg scan_box=1583,842,1871,930 size=700x214 on=G03
2026-12-01 11:06:25 UTC  CROP  P10 P10_c02.jpg scan_box=1700,912,2065,1011 size=700x190 on=G03
2026-12-01 11:06:25 UTC  CROP  P11 P11_c01.jpg scan_box=173,1131,460,1240 size=700x266
2026-12-01 11:06:26 UTC  CROP  P11 P11_c02.jpg scan_box=464,1112,751,1236 size=700x302
2026-12-01 11:06:26 UTC  CROP  P12 P12_c01.jpg scan_box=1565,1398,1819,1478 size=700x220
2026-12-01 11:06:41 UTC  CROP  P13 P13_c01.jpg scan_box=1434,1564,1718,1628 size=700x158
2026-12-01 11:06:41 UTC  CROP  P14 P14_c01.jpg scan_box=281,1415,645,1507 size=700x177 on=G05
2026-12-01 11:06:42 UTC  CROP  P14 P14_c02.jpg scan_box=631,1420,945,1495 size=700x167 on=G05
2026-12-01 11:06:42 UTC  CROP  P14 P14_c03.jpg scan_box=386,1590,710,1645 size=700x119 on=G05
2026-12-01 11:06:43 UTC  CROP  P14 P14_c04.jpg scan_box=712,1580,1034,1639 size=700x128 on=G05
2026-12-01 11:06:43 UTC  CROP  P14 P14_c05.jpg scan_box=713,1628,1047,1677 size=700x103 on=G05
2026-12-01 11:06:43 UTC  CROP  P14 P14_c06.jpg scan_box=1038,1617,1298,1675 size=700x156 on=G05
2026-12-01 11:06:44 UTC  CROP  P09 P09_c02.jpg scan_box=1557,701,1922,788 size=700x167 on=G02
2026-12-01 11:07:12 UTC  READINGS  places=14 letters=26 seen_sha256=0f687dfd3e2ca3c5486de5faa16dff286abedc9358843d58cc731daf115e4e5e
2026-12-01 11:07:30 UTC  CROP  P10 P10_c03.jpg scan_box=580,985,919,1074 size=700x184 on=G03
2026-12-01 11:07:30 UTC  CROP  P09 P09_c03.jpg scan_box=1302,518,2072,759 size=700x219 on=page.jpg
2026-12-01 11:07:31 UTC  CROP  P14 P14_c07.jpg scan_box=898,1574,1229,1637 size=700x133 on=G05
2026-12-01 11:07:31 UTC  CROP  P14 P14_c08.jpg scan_box=430,1626,749,1674 size=700x105 on=G05
2026-12-01 11:07:32 UTC  CROP  P01 P01_c07.jpg scan_box=884,170,1018,236 size=700x345
2026-12-01 11:07:32 UTC  CROP  P01 P01_c08.jpg scan_box=1463,166,1605,243 size=700x380
2026-12-01 11:07:32 UTC  CROP  P07 P07_c02.jpg scan_box=1477,417,1752,492 size=700x191
2026-12-01 11:08:28 UTC  CROP  P10 P10_c04.jpg scan_box=659,997,908,1066 size=700x194 on=G03
2026-12-01 11:08:29 UTC  APPLY  places=14 changed=7 page_sha256=ba4e54a3e8b54fd2f19bf1995a39ba8c4c61aba30c5eb824894c9d7ff1137882 answers_sha256=8f168b9cf7233bf2a8e2949774bf06a3efe9f8e2775f11220fa6589d193ee324 unknown_commands=0
2026-12-01 11:08:52 UTC  APPLY  places=14 changed=7 page_sha256=9ca76b6575ee569ac8e3d2cc07a3ed23d6e84e8c68876061b465add6f652f5d2 answers_sha256=54818b3a2d6e7cb1c7fa2e9b30adcfb9ec33e92224d3ab2e14208268c27ad180 unknown_commands=0
2026-12-01 11:08:53 UTC  DONE  all conditions hold
2026-12-01 11:19:21 UTC  DONE  all conditions hold
```
