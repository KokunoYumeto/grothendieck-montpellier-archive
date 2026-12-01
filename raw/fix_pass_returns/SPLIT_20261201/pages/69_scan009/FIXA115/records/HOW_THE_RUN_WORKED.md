# How the run worked: FIXA115_69_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA115_69_009

Page: cote 69, scan 9. Written by tools/done.py from out/progress.log, 2026-12-01 15:34:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:14:06 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=25
2026-12-01 15:14:37 UTC  CROP  P01 P01_c01.jpg scan_box=238,54,338,127 size=700x511
2026-12-01 15:14:37 UTC  CROP  P02 P02_c01.jpg scan_box=816,130,1030,228 size=700x321
2026-12-01 15:14:37 UTC  CROP  P02 P02_c02.jpg scan_box=1030,130,1319,226 size=700x233
2026-12-01 15:14:37 UTC  CROP  P03 P03_c01.jpg scan_box=388,241,492,313 size=700x485
2026-12-01 15:14:37 UTC  CROP  P04 P04_c01.jpg scan_box=571,243,682,317 size=700x467
2026-12-01 15:14:37 UTC  CROP  P05 P05_c01.jpg scan_box=431,323,718,406 size=700x202
2026-12-01 15:14:37 UTC  CROP  P08 P08_c01.jpg scan_box=779,498,975,575 size=700x275
2026-12-01 15:14:37 UTC  CROP  P09 P09_c01.jpg scan_box=989,502,1167,582 size=700x315
2026-12-01 15:14:37 UTC  CROP  P10 P10_c01.jpg scan_box=1194,492,1411,579 size=700x281
2026-12-01 15:14:37 UTC  CROP  P12 P12_c01.jpg scan_box=880,613,970,698 size=700x661
2026-12-01 15:14:38 UTC  CROP  P13 P13_c01.jpg scan_box=984,608,1197,679 size=700x233
2026-12-01 15:14:38 UTC  CROP  P14 P14_c01.jpg scan_box=1187,564,1333,667 size=700x494
2026-12-01 15:14:38 UTC  CROP  P15 P15_c01.jpg scan_box=543,686,618,784 size=536x700
2026-12-01 15:14:38 UTC  CROP  P16 P16_c01.jpg scan_box=1520,678,1646,754 size=700x422
2026-12-01 15:14:38 UTC  CROP  P17 P17_c01.jpg scan_box=769,765,873,846 size=700x545
2026-12-01 15:14:38 UTC  CROP  P18 P18_c01.jpg scan_box=614,840,1074,912 size=700x110
2026-12-01 15:14:38 UTC  CROP  P18 P18_c02.jpg scan_box=1268,825,1643,905 size=700x149
2026-12-01 15:14:38 UTC  CROP  P19 P19_c01.jpg scan_box=593,916,989,1048 size=700x233
2026-12-01 15:14:38 UTC  CROP  P20 P20_c01.jpg scan_box=178,756,345,877 size=700x507
2026-12-01 15:14:38 UTC  CROP  P21 P21_c01.jpg scan_box=1312,1099,1502,1192 size=700x343
2026-12-01 15:14:52 UTC  CROP  P18 P18_c03.jpg scan_box=677,852,884,909 size=700x193
2026-12-01 15:14:52 UTC  CROP  P18 P18_c04.jpg scan_box=909,850,1088,905 size=700x215
2026-12-01 15:14:52 UTC  CROP  P18 P18_c05.jpg scan_box=1247,829,1409,907 size=700x337
2026-12-01 15:14:52 UTC  CROP  P19 P19_c02.jpg scan_box=974,910,1616,1008 size=700x107
2026-12-01 15:14:53 UTC  CROP  P19 P19_c03.jpg scan_box=580,971,795,1060 size=700x290
2026-12-01 15:14:53 UTC  CROP  P20 P20_c02.jpg scan_box=155,761,518,1136 size=678x700 on=page.jpg
2026-12-01 15:14:53 UTC  CROP  P25 P25_c01.jpg scan_box=1478,1546,1628,1640 size=700x439
2026-12-01 15:14:53 UTC  CROP  P27 P27_c01.jpg scan_box=958,1645,1227,1744 size=700x258
2026-12-01 15:14:53 UTC  CROP  P29 P29_c01.jpg scan_box=850,1747,1151,1833 size=700x200
2026-12-01 15:14:53 UTC  CROP  P31 P31_c01.jpg scan_box=1378,1817,1537,1929 size=700x493
2026-12-01 15:14:53 UTC  CROP  P31 P31_c02.jpg scan_box=1525,1824,1656,1928 size=700x556
2026-12-01 15:14:53 UTC  CROP  P31 P31_c03.jpg scan_box=313,1905,591,2040 size=700x340
2026-12-01 15:14:53 UTC  CROP  P32 P32_c01.jpg scan_box=627,1939,890,2034 size=700x253
2026-12-01 15:14:53 UTC  CROP  P34 P34_c01.jpg scan_box=287,2026,419,2138 size=700x594
2026-12-01 15:14:53 UTC  CROP  P35 P35_c01.jpg scan_box=754,2026,963,2122 size=700x322
2026-12-01 15:14:53 UTC  CROP  P36 P36_c01.jpg scan_box=1231,2017,1400,2118 size=700x418
2026-12-01 15:15:41 UTC  READINGS  places=26 letters=40 seen_sha256=20cad6e340b226673e6aedbbe10ce03408ab258096b67a84bfb1f648055309e9
2026-12-01 15:16:14 UTC  CROP  P20 P20_c03.jpg scan_box=422,833,522,953 size=583x700 on=page.jpg
2026-12-01 15:16:14 UTC  CROP  P18 P18_c06.jpg scan_box=582,837,660,912 size=700x673 on=G03
2026-12-01 15:16:14 UTC  CROP  P18 P18_c07.jpg scan_box=637,839,769,909 size=700x371 on=G03
2026-12-01 15:16:14 UTC  CROP  P19 P19_c04.jpg scan_box=1348,914,1597,995 size=700x228 on=G03
2026-12-01 15:16:14 UTC  CROP  P19 P19_c05.jpg scan_box=735,910,917,985 size=700x288 on=G03
2026-12-01 15:16:14 UTC  CROP  P05 P05_c02.jpg scan_box=482,339,550,397 size=700x597 on=G01
2026-12-01 15:16:14 UTC  CROP  P25 P25_c02.jpg scan_box=1504,1531,1649,1645 size=700x550 on=G04
2026-12-01 15:16:14 UTC  CROP  P31 P31_c04.jpg scan_box=1501,1766,1659,1889 size=700x545 on=G04
2026-12-01 15:16:15 UTC  CROP  P31 P31_c05.jpg scan_box=453,1879,584,1968 size=700x476 on=G04
2026-12-01 15:17:54 UTC  APPLY  places=26 changed=10 page_sha256=5506b63d8c2a09bfe9130a1673e17dc8e256d2781c85da1d61390d9720079485 answers_sha256=3b4c54a829f2bb46dc646da44120cb3769f50bb716e42f53ebb26c692c5e723e unknown_commands=0
2026-12-01 15:17:56 UTC  DONE  all conditions hold
2026-12-01 15:34:29 UTC  DONE  all conditions hold
```
