# How the run worked: Q118_04_118_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_04_118_041

Page: cote 118, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 20:05:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:53:39 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=32
2026-12-02 19:55:46 UTC  CROP  P01 P01_c01.jpg scan_box=430,125,854,254 size=700x213
2026-12-02 19:55:47 UTC  CROP  P02 P02_c01.jpg scan_box=857,45,1243,174 size=700x234
2026-12-02 19:55:47 UTC  CROP  P03 P03_c01.jpg scan_box=1261,144,1415,273 size=700x586
2026-12-02 19:55:48 UTC  CROP  P06 P06_c01.jpg scan_box=1053,318,1498,468 size=700x236
2026-12-02 19:55:49 UTC  CROP  P07 P07_c01.jpg scan_box=911,444,1250,570 size=700x260
2026-12-02 19:55:49 UTC  CROP  P08 P08_c01.jpg scan_box=1531,431,1754,566 size=700x424
2026-12-02 19:55:49 UTC  CROP  P08 P08_c02.jpg scan_box=754,545,1044,664 size=700x287
2026-12-02 19:55:50 UTC  CROP  P09 P09_c01.jpg scan_box=1306,544,1440,665 size=700x632
2026-12-02 19:55:51 UTC  CROP  P10 P10_c01.jpg scan_box=270,741,594,823 size=700x177
2026-12-02 19:55:51 UTC  CROP  P11 P11_c01.jpg scan_box=473,820,1095,962 size=700x160
2026-12-02 19:55:52 UTC  CROP  P12 P12_c01.jpg scan_box=475,938,852,1059 size=700x225
2026-12-02 19:55:52 UTC  CROP  P12 P12_c02.jpg scan_box=836,932,1048,1058 size=700x416
2026-12-02 19:55:53 UTC  CROP  P13 P13_c01.jpg scan_box=1510,1132,1683,1229 size=700x392
2026-12-02 19:55:54 UTC  CROP  P16 P16_c01.jpg scan_box=650,1339,1105,1697 size=700x551 on=page.jpg
2026-12-02 19:55:54 UTC  CROP  P20 P20_c01.jpg scan_box=789,1785,1367,1926 size=700x171
2026-12-02 19:55:55 UTC  CROP  P22 P22_c01.jpg scan_box=295,1957,757,2084 size=700x192
2026-12-02 19:55:55 UTC  CROP  P23 P23_c01.jpg scan_box=1121,1923,1421,2019 size=700x224
2026-12-02 19:55:56 UTC  CROP  P25 P25_c01.jpg scan_box=325,2050,632,2149 size=700x226
2026-12-02 19:55:57 UTC  CROP  P28 P28_c01.jpg scan_box=1099,2046,1517,2155 size=700x183
2026-12-02 19:55:58 UTC  CROP  P29 P29_c01.jpg scan_box=474,2149,785,2281 size=700x297
2026-12-02 19:55:59 UTC  CROP  P29 P29_c02.jpg scan_box=786,2135,1309,2250 size=700x154
2026-12-02 19:56:00 UTC  CROP  P29 P29_c03.jpg scan_box=826,2266,1253,2355 size=700x146
2026-12-02 19:56:02 UTC  CROP  P29 P29_c04.jpg scan_box=1270,2113,1751,2377 size=700x384 on=page.jpg
2026-12-02 19:56:03 UTC  CROP  P31 P31_c01.jpg scan_box=1082,2354,1518,2450 size=700x154
2026-12-02 19:56:03 UTC  CROP  P33 P33_c01.jpg scan_box=165,420,608,757 size=700x533
2026-12-02 19:56:04 UTC  CROP  P34 P34_c01.jpg scan_box=199,2334,497,2483 size=700x350
2026-12-02 19:57:47 UTC  CROP  P29 P29_c05.jpg scan_box=312,2259,634,2360 size=700x220
2026-12-02 19:57:48 UTC  CROP  P13 P13_c02.jpg scan_box=296,1154,782,1263 size=700x157 on=G03
2026-12-02 19:58:25 UTC  READINGS  places=21 letters=40 seen_sha256=374418f36898f128960e814bdb9783648effeabd3eadbfd5b426f90cc97451b1
2026-12-02 20:01:50 UTC  CROP  P06 P06_c02.jpg scan_box=1130,339,1240,467 size=602x700
2026-12-02 20:05:31 UTC  APPLY  places=21 changed=16 page_sha256=e5516b6ac04ab7d6e6d24995b4d301c9d56881d09253cfe365d897c912e4b999 answers_sha256=c64e58cad73d070a9060bbe5e689074b747df808cdedf76965c312c34533aa8c unknown_commands=0
2026-12-02 20:05:31 UTC  DONE  all conditions hold
```
