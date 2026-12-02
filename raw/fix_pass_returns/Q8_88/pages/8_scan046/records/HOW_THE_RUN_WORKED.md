# How the run worked: Q8_88_8_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_88_8_046

Page: cote 8, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:52 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=28
2026-12-02 11:31:37 UTC  CROP  P01 P01_c01.jpg scan_box=181,111,474,200 size=700x213
2026-12-02 11:31:37 UTC  CROP  P02 P02_c01.jpg scan_box=474,145,553,191 size=700x408
2026-12-02 11:31:38 UTC  CROP  P03 P03_c01.jpg scan_box=992,210,1477,273 size=700x91
2026-12-02 11:31:38 UTC  CROP  P04 P04_c01.jpg scan_box=515,276,639,344 size=700x384
2026-12-02 11:31:38 UTC  CROP  P05 P05_c01.jpg scan_box=1272,260,1641,337 size=700x146
2026-12-02 11:31:38 UTC  CROP  P07 P07_c01.jpg scan_box=766,516,982,575 size=700x191
2026-12-02 11:31:38 UTC  CROP  P08 P08_c01.jpg scan_box=497,593,705,690 size=700x326
2026-12-02 11:31:38 UTC  CROP  P09 P09_c01.jpg scan_box=1363,574,1477,667 size=700x571
2026-12-02 11:31:39 UTC  CROP  P13 P13_c01.jpg scan_box=1379,883,1565,952 size=700x260
2026-12-02 11:31:39 UTC  CROP  P14 P14_c01.jpg scan_box=937,989,1404,1054 size=700x97
2026-12-02 11:31:39 UTC  CROP  P16 P16_c01.jpg scan_box=346,1102,608,1184 size=700x219
2026-12-02 11:31:39 UTC  CROP  P16 P16_c02.jpg scan_box=1427,1058,1575,1122 size=700x303
2026-12-02 11:31:39 UTC  CROP  P19 P19_c01.jpg scan_box=1105,1259,1233,1375 size=700x634
2026-12-02 11:31:40 UTC  CROP  P19 P19_c02.jpg scan_box=491,1286,735,1369 size=700x238
2026-12-02 11:31:40 UTC  CROP  P21 P21_c01.jpg scan_box=238,1489,342,1568 size=700x532
2026-12-02 11:31:40 UTC  CROP  P22 P22_c01.jpg scan_box=995,1400,1126,1514 size=700x609
2026-12-02 11:31:40 UTC  CROP  P22 P22_c02.jpg scan_box=605,1447,887,1556 size=700x271
2026-12-02 11:31:40 UTC  CROP  P23 P23_c01.jpg scan_box=836,1525,1203,1627 size=700x195
2026-12-02 11:31:41 UTC  CROP  P24 P24_c01.jpg scan_box=636,1616,805,1676 size=700x249
2026-12-02 11:31:41 UTC  CROP  P25 P25_c01.jpg scan_box=656,1630,966,1708 size=700x176
2026-12-02 11:31:41 UTC  CROP  P26 P26_c01.jpg scan_box=1252,1667,1618,1750 size=700x159
2026-12-02 11:31:41 UTC  CROP  P26 P26_c02.jpg scan_box=302,1783,952,1872 size=700x96
2026-12-02 11:31:41 UTC  CROP  P27 P27_c01.jpg scan_box=952,1854,1145,1920 size=700x239
2026-12-02 11:31:42 UTC  CROP  P28 P28_c01.jpg scan_box=313,1958,556,2031 size=700x210
2026-12-02 11:31:42 UTC  CROP  P29 P29_c01.jpg scan_box=712,2010,798,2087 size=700x627
2026-12-02 11:31:42 UTC  CROP  P29 P29_c02.jpg scan_box=1234,1990,1364,2085 size=700x512
2026-12-02 11:33:06 UTC  CROP  P18 P18_c01.jpg scan_box=256,1310,338,1378 size=700x580
2026-12-02 11:33:06 UTC  CROP  P22 P22_c03.jpg scan_box=1108,1415,1217,1534 size=641x700
2026-12-02 11:33:06 UTC  CROP  P26 P26_c03.jpg scan_box=786,1752,1109,1821 size=700x150
2026-12-02 11:33:06 UTC  CROP  P29 P29_c03.jpg scan_box=1287,1986,1586,2081 size=700x222
2026-12-02 11:33:38 UTC  READINGS  places=25 letters=49 seen_sha256=48cbc477cee695d98582a85215c56936501f431fc46545b666e9254cba3346d2
2026-12-02 11:36:04 UTC  CROP  X01 X01_c01.jpg scan_box=1426,272,1636,335 size=700x210 on=G01
2026-12-02 11:37:55 UTC  APPLY  places=25 changed=11 page_sha256=c8abb7f3b747a70672dee297ad4adbdbb2dd15e630b17b76edcac60c786de0e9 answers_sha256=e249f8e30842a7b9333b460829eefe62cc25a8196714dbda97c5da12626e7822 unknown_commands=0
2026-12-02 11:37:55 UTC  DONE  all conditions hold
2026-12-02 11:55:59 UTC  APPLY  places=25 changed=11 page_sha256=c8abb7f3b747a70672dee297ad4adbdbb2dd15e630b17b76edcac60c786de0e9 answers_sha256=5d901445229e53e9652c0501a8b9e32b19bdc775916da23144f36b14df570aa7 unknown_commands=0
2026-12-02 11:55:59 UTC  DONE  all conditions hold
2026-12-02 11:57:36 UTC  DONE  all conditions hold
```
