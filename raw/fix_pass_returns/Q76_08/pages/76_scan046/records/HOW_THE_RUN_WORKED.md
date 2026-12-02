# How the run worked: Q76_08_76_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_08_76_046

Page: cote 76, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 13:38:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 6 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:12:51 UTC  PLACES  places=26 pictures=3 his=0 placed_by_map=36
2026-12-02 13:14:44 UTC  CROP  P01 P01_c01.jpg scan_box=454,65,612,129 size=700x284
2026-12-02 13:14:45 UTC  CROP  P02 P02_c01.jpg scan_box=665,36,1105,139 size=700x164
2026-12-02 13:14:45 UTC  CROP  P06 P06_c01.jpg scan_box=1145,186,1334,238 size=700x193
2026-12-02 13:14:45 UTC  CROP  P07 P07_c01.jpg scan_box=1318,169,1493,237 size=700x272
2026-12-02 13:14:45 UTC  CROP  P08 P08_c01.jpg scan_box=357,186,575,262 size=700x244
2026-12-02 13:14:46 UTC  CROP  P11 P11_c01.jpg scan_box=1177,214,1328,279 size=700x301
2026-12-02 13:14:46 UTC  CROP  P13 P13_c01.jpg scan_box=338,253,476,322 size=700x350
2026-12-02 13:14:46 UTC  CROP  P15 P15_c01.jpg scan_box=1004,275,1134,331 size=700x302
2026-12-02 13:14:46 UTC  CROP  P16 P16_c01.jpg scan_box=380,313,672,369 size=700x134
2026-12-02 13:14:47 UTC  CROP  P17 P17_c01.jpg scan_box=128,357,464,433 size=700x158
2026-12-02 13:14:47 UTC  CROP  P18 P18_c01.jpg scan_box=474,365,847,431 size=700x124
2026-12-02 13:14:47 UTC  CROP  P20 P20_c01.jpg scan_box=922,360,1117,433 size=700x262
2026-12-02 13:14:47 UTC  CROP  P22 P22_c01.jpg scan_box=348,1351,454,1434 size=700x548
2026-12-02 13:14:47 UTC  CROP  P23 P23_c01.jpg scan_box=462,1383,540,1444 size=700x547
2026-12-02 13:14:48 UTC  CROP  P24 P24_c01.jpg scan_box=534,1366,677,1464 size=700x480
2026-12-02 13:15:47 UTC  CROP  P25 P25_c01.jpg scan_box=64,1440,637,1639 size=700x243
2026-12-02 13:15:47 UTC  CROP  P27 P27_c01.jpg scan_box=112,1623,574,1717 size=700x142
2026-12-02 13:15:47 UTC  CROP  P27 P27_c02.jpg scan_box=561,1616,937,1725 size=700x203
2026-12-02 13:15:47 UTC  CROP  P29 P29_c01.jpg scan_box=72,1700,445,1824 size=700x233 on=G03
2026-12-02 13:15:48 UTC  CROP  P29 P29_c02.jpg scan_box=432,1704,889,1886 size=700x279 on=G03
2026-12-02 13:15:48 UTC  CROP  P30 P30_c01.jpg scan_box=851,1756,1269,1857 size=700x169 on=G03
2026-12-02 13:15:48 UTC  CROP  P31 P31_c01.jpg scan_box=942,1876,1164,1981 size=700x331 on=G03
2026-12-02 13:15:48 UTC  CROP  P32 P32_c01.jpg scan_box=36,1846,418,2064 size=700x399
2026-12-02 13:15:48 UTC  CROP  P32 P32_c02.jpg scan_box=395,1879,953,1940 size=700x77
2026-12-02 13:15:48 UTC  CROP  P33 P33_c01.jpg scan_box=1067,1924,1439,2065 size=700x265
2026-12-02 13:15:48 UTC  CROP  P34 P34_c01.jpg scan_box=101,2047,475,2201 size=700x288
2026-12-02 13:15:49 UTC  CROP  P35 P35_c01.jpg scan_box=581,2042,1055,2212 size=700x251
2026-12-02 13:15:49 UTC  CROP  P36 P36_c01.jpg scan_box=1061,2066,1461,2202 size=700x238
2026-12-02 13:17:17 UTC  CROP  P15 P15_c02.jpg scan_box=952,273,1033,331 size=700x501
2026-12-02 13:17:17 UTC  CROP  P25 P25_c02.jpg scan_box=325,1404,669,1543 size=700x283 on=G01
2026-12-02 13:17:17 UTC  CROP  P26 P26_c01.jpg scan_box=935,1519,1267,1646 size=700x268 on=G02
2026-12-02 13:17:18 UTC  CROP  P28 P28_c01.jpg scan_box=918,1612,1478,1750 size=700x172 on=G02
2026-12-02 13:17:18 UTC  CROP  P36 P36_c02.jpg scan_box=1120,2068,1286,2131 size=700x266
2026-12-02 13:18:43 UTC  READINGS  places=26 letters=51 seen_sha256=cced4c28592e73b9b39d7b527db5fe513d23ea475727a26e38b19bc3aeb90445
2026-12-02 13:20:27 UTC  CROP  P31 P31_c02.jpg scan_box=228,1906,400,1965 size=700x240 on=G03
2026-12-02 13:20:27 UTC  CROP  P37 P37_c01.jpg scan_box=166,1747,455,1822 size=700x182 on=G03
2026-12-02 13:25:53 UTC  CROP  X01 X01_c01.jpg scan_box=1142,228,1334,272 size=700x160 on=G01
2026-12-02 13:27:12 UTC  CROP  X02 X02_c01.jpg scan_box=232,67,335,123 size=700x381 on=G01
2026-12-02 13:27:12 UTC  CROP  X03 X03_c01.jpg scan_box=229,117,337,176 size=700x382 on=G01
2026-12-02 13:27:12 UTC  CROP  X04 X04_c01.jpg scan_box=232,186,354,253 size=700x384 on=G01
2026-12-02 13:27:12 UTC  CROP  X05 X05_c01.jpg scan_box=236,250,362,314 size=700x356 on=G01
2026-12-02 13:31:08 UTC  APPLY-STOPPED  out/extra.tsv, row 5: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 13:31:44 UTC  APPLY  places=26 changed=16 page_sha256=f5f3cb1f9a14fec30803378afc8372b3bca120a98d6b553ab602585575a6a8d8 answers_sha256=f7b083a069b7979f95b221d85c149793f0adc525511149edd419d17e8cb24616 unknown_commands=0
2026-12-02 13:31:44 UTC  DONE  all conditions hold
2026-12-02 13:38:07 UTC  DONE  all conditions hold
2026-12-02 13:38:27 UTC  DONE  all conditions hold
```
