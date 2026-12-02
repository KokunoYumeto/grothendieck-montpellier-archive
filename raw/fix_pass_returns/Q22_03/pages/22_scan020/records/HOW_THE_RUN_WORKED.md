# How the run worked: Q22_03_22_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_03_22_020

Page: cote 22, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 09:21:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 24 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:46:45 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=27
2026-12-02 08:48:04 UTC  CROP  P01 P01_c01.jpg scan_box=752,190,1058,276 size=700x197
2026-12-02 08:48:04 UTC  CROP  P02 P02_c01.jpg scan_box=514,277,688,363 size=700x346
2026-12-02 08:48:05 UTC  CROP  P03 P03_c01.jpg scan_box=1347,275,1511,358 size=700x354
2026-12-02 08:48:05 UTC  CROP  P04 P04_c01.jpg scan_box=580,360,729,437 size=700x362
2026-12-02 08:48:05 UTC  CROP  P05 P05_c01.jpg scan_box=473,454,749,524 size=700x178
2026-12-02 08:48:05 UTC  CROP  P06 P06_c01.jpg scan_box=1288,446,1389,538 size=700x638
2026-12-02 08:48:05 UTC  CROP  P07 P07_c01.jpg scan_box=874,549,1022,628 size=700x374
2026-12-02 08:48:05 UTC  CROP  P08 P08_c01.jpg scan_box=925,645,1244,713 size=700x149
2026-12-02 08:48:06 UTC  CROP  P09 P09_c01.jpg scan_box=1424,646,1524,735 size=700x623
2026-12-02 08:48:06 UTC  CROP  P10 P10_c01.jpg scan_box=1040,826,1114,912 size=602x700
2026-12-02 08:48:06 UTC  CROP  P11 P11_c01.jpg scan_box=640,907,849,994 size=700x291
2026-12-02 08:48:06 UTC  CROP  P12 P12_c01.jpg scan_box=1112,923,1355,1003 size=700x230
2026-12-02 08:48:06 UTC  CROP  P13 P13_c01.jpg scan_box=665,1218,1103,1301 size=700x133
2026-12-02 08:48:07 UTC  CROP  P14 P14_c01.jpg scan_box=364,1313,627,1401 size=700x234
2026-12-02 08:48:07 UTC  CROP  P15 P15_c01.jpg scan_box=1020,1305,1344,1390 size=700x184
2026-12-02 08:48:07 UTC  CROP  P16 P16_c01.jpg scan_box=374,1412,583,1493 size=700x271
2026-12-02 08:48:07 UTC  CROP  P17 P17_c01.jpg scan_box=959,1404,1062,1496 size=700x625
2026-12-02 08:48:07 UTC  CROP  P18 P18_c01.jpg scan_box=1511,1515,1607,1596 size=700x591
2026-12-02 08:48:07 UTC  CROP  P19 P19_c01.jpg scan_box=535,1688,658,1788 size=700x569
2026-12-02 08:48:08 UTC  CROP  P20 P20_c01.jpg scan_box=1236,1712,1554,1795 size=700x183
2026-12-02 08:48:08 UTC  CROP  P21 P21_c01.jpg scan_box=378,1818,552,1884 size=700x266
2026-12-02 08:48:08 UTC  CROP  P22 P22_c01.jpg scan_box=726,1814,796,1887 size=671x700
2026-12-02 08:48:08 UTC  CROP  P23 P23_c01.jpg scan_box=1135,1811,1267,1882 size=700x377
2026-12-02 08:48:08 UTC  CROP  P24 P24_c01.jpg scan_box=567,1899,699,1968 size=700x366
2026-12-02 08:48:08 UTC  CROP  P25 P25_c01.jpg scan_box=1337,1895,1443,1975 size=700x528
2026-12-02 08:48:09 UTC  CROP  P26 P26_c01.jpg scan_box=1018,1988,1101,2050 size=700x523
2026-12-02 08:48:09 UTC  CROP  P27 P27_c01.jpg scan_box=379,2044,772,2135 size=700x162
2026-12-02 08:48:09 UTC  CROP  P28 P28_c01.jpg scan_box=125,312,252,426 size=700x628 on=page.jpg
2026-12-02 08:48:09 UTC  CROP  P29 P29_c01.jpg scan_box=30,677,374,1154 size=505x700 on=page.jpg
2026-12-02 08:48:09 UTC  CROP  P30 P30_c01.jpg scan_box=3,1028,435,1553 size=576x700 on=page.jpg
2026-12-02 08:48:09 UTC  CROP  P30 P30_c02.jpg scan_box=7,1313,610,1862 size=700x637 on=page.jpg
2026-12-02 08:50:49 UTC  CROP  P30 P30_c03.jpg scan_box=194,997,461,1325 size=570x700 on=page.jpg
2026-12-02 08:51:44 UTC  READINGS  places=30 letters=58 seen_sha256=70a3f8dd4eeb71d89fb212817ea54104b6082acccbdc167001f3b69ad4d152fa
2026-12-02 08:56:14 UTC  CROP  X02 X02_c01.jpg scan_box=468,541,678,618 size=700x257 on=G01
2026-12-02 08:59:03 UTC  APPLY  places=30 changed=13 page_sha256=024be762b6b3fc42d64141be0d7757a7e8cf231374ba627789df3a5db4251da9 answers_sha256=06f57481291815c204c805929e8b1f187cfb67627b2c0ca30f45c6ee0ceb5f4f unknown_commands=0
2026-12-02 08:59:03 UTC  DONE  all conditions hold
2026-12-02 09:21:38 UTC  DONE  all conditions hold
```
