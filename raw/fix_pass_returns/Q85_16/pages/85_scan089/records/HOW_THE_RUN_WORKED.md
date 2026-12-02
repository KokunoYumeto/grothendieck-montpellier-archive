# How the run worked: Q85_16_85_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_16_85_089

Page: cote 85, scan 89. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:03 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=18
2026-12-02 11:51:05 UTC  CROP  P01 P01_c01.jpg scan_box=281,71,370,135 size=700x503
2026-12-02 11:51:06 UTC  CROP  P02 P02_c01.jpg scan_box=382,87,436,136 size=700x635
2026-12-02 11:51:06 UTC  CROP  P03 P03_c01.jpg scan_box=544,199,728,291 size=700x350
2026-12-02 11:51:06 UTC  CROP  P03 P03_c02.jpg scan_box=774,209,1193,303 size=700x157
2026-12-02 11:51:06 UTC  CROP  P04 P04_c01.jpg scan_box=279,305,500,378 size=700x231
2026-12-02 11:51:06 UTC  CROP  P05 P05_c01.jpg scan_box=786,313,888,376 size=700x432
2026-12-02 11:51:06 UTC  CROP  P06 P06_c01.jpg scan_box=1055,308,1252,378 size=700x249
2026-12-02 11:51:06 UTC  CROP  P07 P07_c01.jpg scan_box=510,400,736,494 size=700x291
2026-12-02 11:51:07 UTC  CROP  P07 P07_c02.jpg scan_box=1108,416,1559,489 size=700x113
2026-12-02 11:51:07 UTC  CROP  P08 P08_c01.jpg scan_box=528,744,1050,893 size=700x200
2026-12-02 11:51:07 UTC  CROP  P08 P08_c02.jpg scan_box=994,792,1508,894 size=700x139
2026-12-02 11:51:07 UTC  CROP  P08 P08_c03.jpg scan_box=1041,1073,1598,1241 size=700x211
2026-12-02 11:51:07 UTC  CROP  P09 P09_c01.jpg scan_box=617,1239,773,1353 size=700x512
2026-12-02 11:51:07 UTC  CROP  P10 P10_c01.jpg scan_box=542,1385,769,1464 size=700x244
2026-12-02 11:51:08 UTC  CROP  P11 P11_c01.jpg scan_box=1282,1491,1409,1559 size=700x375
2026-12-02 11:51:08 UTC  CROP  P12 P12_c01.jpg scan_box=285,1621,443,1696 size=700x332
2026-12-02 11:51:08 UTC  CROP  P14 P14_c01.jpg scan_box=782,1802,1211,1931 size=700x210
2026-12-02 11:51:08 UTC  CROP  P15 P15_c01.jpg scan_box=295,1923,498,2028 size=700x362
2026-12-02 11:51:08 UTC  CROP  P15 P15_c02.jpg scan_box=653,1911,883,2001 size=700x274
2026-12-02 11:51:08 UTC  CROP  P16 P16_c01.jpg scan_box=700,1998,1143,2124 size=700x199
2026-12-02 11:51:09 UTC  CROP  P17 P17_c01.jpg scan_box=1272,2002,1364,2075 size=700x555
2026-12-02 11:51:09 UTC  CROP  P18 P18_c01.jpg scan_box=1091,2092,1279,2203 size=700x413
2026-12-02 11:51:09 UTC  CROP  P18 P18_c02.jpg scan_box=1391,2061,1600,2134 size=700x244
2026-12-02 11:51:09 UTC  CROP  X01 X01_c01.jpg scan_box=879,1394,958,1453 size=700x523 on=G03
2026-12-02 11:52:39 UTC  READINGS  places=17 letters=32 seen_sha256=cb18a39c2262a0095655793ad252df3f800d4288f330bb1e07aba8717d9b8a8c
2026-12-02 11:54:37 UTC  APPLY  places=17 changed=10 page_sha256=5703f1807910282a185c09f66b901d082904e0beea432771ac7d5d4c1091b8f2 answers_sha256=e1825d88f2ad5c824b6f7d90b67d5fa801cd6bfae58f06f3be182b9b1d76eeb7 unknown_commands=0
2026-12-02 11:54:37 UTC  DONE  all conditions hold
2026-12-02 12:07:19 UTC  DONE  all conditions hold
```
