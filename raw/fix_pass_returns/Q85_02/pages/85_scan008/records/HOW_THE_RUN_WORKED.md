# How the run worked: Q85_02_85_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_02_85_008

Page: cote 85, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:22:00 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=35
2026-12-03 08:23:09 UTC  CROP  P01 P01_c01.jpg scan_box=432,57,609,142 size=700x336
2026-12-03 08:23:09 UTC  CROP  P03 P03_c01.jpg scan_box=873,147,1201,233 size=700x184
2026-12-03 08:23:09 UTC  CROP  P04 P04_c01.jpg scan_box=1386,173,1458,211 size=700x369
2026-12-03 08:23:10 UTC  CROP  P05 P05_c01.jpg scan_box=595,207,1028,280 size=700x118
2026-12-03 08:23:10 UTC  CROP  P08 P08_c01.jpg scan_box=414,425,476,481 size=700x632
2026-12-03 08:23:10 UTC  CROP  P09 P09_c01.jpg scan_box=687,544,887,616 size=700x252
2026-12-03 08:23:10 UTC  CROP  P10 P10_c01.jpg scan_box=852,642,1415,745 size=700x128
2026-12-03 08:23:10 UTC  CROP  P11 P11_c01.jpg scan_box=302,919,705,1024 size=700x182
2026-12-03 08:23:10 UTC  CROP  P12 P12_c01.jpg scan_box=658,1022,852,1075 size=700x191
2026-12-03 08:23:10 UTC  CROP  P13 P13_c01.jpg scan_box=924,1096,1145,1171 size=700x238
2026-12-03 08:23:10 UTC  CROP  P14 P14_c01.jpg scan_box=1179,1058,1438,1159 size=700x273
2026-12-03 08:23:11 UTC  CROP  P16 P16_c01.jpg scan_box=602,1121,739,1220 size=700x506
2026-12-03 08:23:44 UTC  CROP  P19 P19_c01.jpg scan_box=973,1251,1630,1324 size=700x78
2026-12-03 08:23:45 UTC  CROP  P20 P20_c01.jpg scan_box=553,1314,712,1450 size=700x599
2026-12-03 08:23:45 UTC  CROP  P21 P21_c01.jpg scan_box=1138,1341,1644,1432 size=700x126
2026-12-03 08:23:45 UTC  CROP  P22 P22_c01.jpg scan_box=540,1442,647,1492 size=700x327
2026-12-03 08:23:45 UTC  CROP  P23 P23_c01.jpg scan_box=814,1516,1390,1587 size=700x86
2026-12-03 08:23:45 UTC  CROP  P25 P25_c01.jpg scan_box=1108,1590,1564,1716 size=700x193
2026-12-03 08:23:45 UTC  CROP  P26 P26_c01.jpg scan_box=467,1711,1058,1805 size=700x111
2026-12-03 08:23:45 UTC  CROP  P27 P27_c01.jpg scan_box=315,1880,820,1955 size=700x104
2026-12-03 08:23:46 UTC  CROP  P31 P31_c01.jpg scan_box=1056,1943,1242,2026 size=700x312
2026-12-03 08:23:46 UTC  CROP  P33 P33_c01.jpg scan_box=690,2011,1370,2093 size=700x84
2026-12-03 08:23:46 UTC  CROP  P34 P34_c01.jpg scan_box=1359,2035,1666,2128 size=700x212
2026-12-03 08:23:46 UTC  CROP  P35 P35_c01.jpg scan_box=1316,2165,1658,2253 size=700x180
2026-12-03 08:23:46 UTC  CROP  P37 P37_c01.jpg scan_box=51,1650,182,1788 size=664x700 on=G04
2026-12-03 08:25:08 UTC  READINGS  places=26 letters=50 seen_sha256=fba8e73274504b94f3e83068520ee29afdf815a1679f8acd703b5016e4a1ce34
2026-12-03 08:26:03 UTC  CROP  P05 P05_c02.jpg scan_box=751,217,845,267 size=700x372
2026-12-03 08:26:03 UTC  CROP  P20 P20_c02.jpg scan_box=1430,1261,1663,1328 size=700x201
2026-12-03 08:26:03 UTC  CROP  P15 P15_c01.jpg scan_box=1450,1091,1553,1145 size=700x367
2026-12-03 08:28:04 UTC  APPLY  places=26 changed=9 page_sha256=4502983f489a9f10dd33be1a1795037e04aa281c5ed977e9a2dfcd3f7c655cd4 answers_sha256=68283886c91ecc27e813c194cc2abddb2aa892cbce43a95b048b1b5d28a5737e unknown_commands=0
2026-12-03 08:28:04 UTC  DONE  all conditions hold
```
