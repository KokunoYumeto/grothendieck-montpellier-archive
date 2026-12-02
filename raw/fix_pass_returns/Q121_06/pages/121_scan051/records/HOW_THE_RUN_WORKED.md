# How the run worked: Q121_06_121_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_06_121_051

Page: cote 121, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:08 UTC  PLACES  places=29 pictures=4 his=0 placed_by_map=39
2026-12-02 09:25:22 UTC  CROP  P01 P01_c01.jpg scan_box=924,156,1124,222 size=700x231
2026-12-02 09:25:22 UTC  CROP  P02 P02_c01.jpg scan_box=1244,111,1437,191 size=700x290
2026-12-02 09:25:22 UTC  CROP  P03 P03_c01.jpg scan_box=1449,136,1669,233 size=700x309
2026-12-02 09:25:22 UTC  CROP  P04 P04_c01.jpg scan_box=209,345,319,429 size=700x535
2026-12-02 09:25:23 UTC  CROP  P05 P05_c01.jpg scan_box=324,615,1022,718 size=700x103
2026-12-02 09:25:23 UTC  CROP  P06 P06_c01.jpg scan_box=1285,666,1448,729 size=700x271
2026-12-02 09:25:23 UTC  CROP  P08 P08_c01.jpg scan_box=1005,766,1643,843 size=700x84
2026-12-02 09:25:23 UTC  CROP  P10 P10_c01.jpg scan_box=1469,812,1614,890 size=700x377
2026-12-02 09:25:23 UTC  CROP  P12 P12_c01.jpg scan_box=1200,871,1613,986 size=700x195
2026-12-02 09:25:23 UTC  CROP  P13 P13_c01.jpg scan_box=248,990,655,1104 size=700x196
2026-12-02 09:25:23 UTC  CROP  P13 P13_c02.jpg scan_box=695,973,1135,1096 size=700x196
2026-12-02 09:25:24 UTC  CROP  P14 P14_c01.jpg scan_box=243,1106,609,1194 size=700x168
2026-12-02 09:25:24 UTC  CROP  P16 P16_c01.jpg scan_box=1545,1083,1656,1182 size=700x624
2026-12-02 09:25:24 UTC  CROP  P19 P19_c01.jpg scan_box=969,1476,1330,1571 size=700x184
2026-12-02 09:25:24 UTC  CROP  P21 P21_c01.jpg scan_box=432,1573,601,1691 size=700x489
2026-12-02 09:25:24 UTC  CROP  P22 P22_c01.jpg scan_box=547,1597,750,1709 size=700x386
2026-12-02 09:25:24 UTC  CROP  P24 P24_c01.jpg scan_box=1024,1568,1175,1692 size=700x575
2026-12-02 09:25:24 UTC  CROP  P25 P25_c01.jpg scan_box=1181,1578,1270,1689 size=561x700
2026-12-02 09:25:25 UTC  CROP  P26 P26_c01.jpg scan_box=1325,1597,1406,1683 size=659x700
2026-12-02 09:25:25 UTC  CROP  P27 P27_c01.jpg scan_box=1573,1570,1658,1686 size=513x700
2026-12-02 09:25:25 UTC  CROP  P29 P29_c01.jpg scan_box=697,1727,945,1802 size=700x212
2026-12-02 09:25:25 UTC  CROP  P31 P31_c01.jpg scan_box=932,1778,1455,1900 size=700x163
2026-12-02 09:25:25 UTC  CROP  P32 P32_c01.jpg scan_box=464,1919,618,2001 size=700x373
2026-12-02 09:25:25 UTC  CROP  P33 P33_c01.jpg scan_box=853,1884,1143,1996 size=700x270
2026-12-02 09:25:26 UTC  CROP  P34 P34_c01.jpg scan_box=203,2014,339,2090 size=700x391
2026-12-02 09:25:26 UTC  CROP  P35 P35_c01.jpg scan_box=440,1996,865,2107 size=700x183
2026-12-02 09:25:26 UTC  CROP  P36 P36_c01.jpg scan_box=1061,1988,1583,2092 size=700x139
2026-12-02 09:25:26 UTC  CROP  P37 P37_c01.jpg scan_box=595,2086,815,2200 size=700x363
2026-12-02 09:25:26 UTC  CROP  P38 P38_c01.jpg scan_box=1115,2076,1316,2172 size=700x334
2026-12-02 09:25:26 UTC  CROP  P39 P39_c01.jpg scan_box=1321,2104,1434,2161 size=700x353
2026-12-02 09:26:28 UTC  CROP  P36 P36_c02.jpg scan_box=1029,2022,1150,2082 size=700x347
2026-12-02 09:26:28 UTC  CROP  P05 P05_c02.jpg scan_box=538,633,778,703 size=700x204
2026-12-02 09:26:28 UTC  CROP  P19 P19_c02.jpg scan_box=974,1473,1184,1576 size=700x343
2026-12-02 09:27:09 UTC  READINGS  places=29 letters=58 seen_sha256=6e912ca2793a4578dd01d47e0401c96aecab39ebaca21ada48d90740030e65d6
2026-12-02 09:29:04 UTC  CROP  P10 P10_c02.jpg scan_box=1242,816,1623,890 size=700x136
2026-12-02 09:30:41 UTC  APPLY  places=29 changed=8 page_sha256=1889019f72ca6839d7ba6155b3608fcd1992535b74680963008a3f354b337377 answers_sha256=dcc20bb49dff34fe2983260042f4585b9dc22bb7b0389f556f49c5132a112d1b unknown_commands=0
2026-12-02 09:30:41 UTC  DONE  all conditions hold
2026-12-02 09:38:16 UTC  APPLY  places=29 changed=8 page_sha256=1889019f72ca6839d7ba6155b3608fcd1992535b74680963008a3f354b337377 answers_sha256=72944745ade6b82b1171c5da3b5be7d0b0770d39d6aca9034f15c18eca64da1c unknown_commands=0
2026-12-02 09:38:16 UTC  DONE  all conditions hold
2026-12-02 09:39:24 UTC  DONE  all conditions hold
```
