# How the run worked: Q161x2_01_161-2_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_01_161-2_037

Page: cote 161-2, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 24 |

| decided by | places |
|---|---|
| INK | 11 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 11 |
| low | 10 |
| medium | 14 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 25 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:36:40 UTC  PLACES  places=35 pictures=2 his=0 placed_by_map=32
2026-12-02 08:38:05 UTC  CROP  P01 P01_c01.jpg scan_box=906,24,1292,513 size=553x700
2026-12-02 08:38:06 UTC  CROP  P02 P02_c01.jpg scan_box=1012,12,1299,142 size=700x317
2026-12-02 08:38:06 UTC  CROP  P03 P03_c01.jpg scan_box=21,26,869,284 size=700x213
2026-12-02 08:38:06 UTC  CROP  P04 P04_c01.jpg scan_box=53,219,231,343 size=700x488
2026-12-02 08:38:06 UTC  CROP  P05 P05_c01.jpg scan_box=113,268,284,346 size=700x319
2026-12-02 08:38:06 UTC  CROP  P06 P06_c01.jpg scan_box=269,269,410,351 size=700x407
2026-12-02 08:38:06 UTC  CROP  P07 P07_c01.jpg scan_box=132,336,309,441 size=700x415
2026-12-02 08:38:07 UTC  CROP  P08 P08_c01.jpg scan_box=291,332,473,435 size=700x396
2026-12-02 08:38:07 UTC  CROP  P09 P09_c01.jpg scan_box=404,341,722,488 size=700x324
2026-12-02 08:38:07 UTC  CROP  P10 P10_c01.jpg scan_box=113,489,315,587 size=700x340
2026-12-02 08:38:07 UTC  CROP  P11 P11_c01.jpg scan_box=329,477,477,593 size=700x549
2026-12-02 08:38:07 UTC  CROP  P12 P12_c01.jpg scan_box=619,372,911,576 size=700x489
2026-12-02 08:38:07 UTC  CROP  P13 P13_c01.jpg scan_box=244,569,470,665 size=700x297
2026-12-02 08:38:08 UTC  CROP  P14 P14_c01.jpg scan_box=450,545,669,651 size=700x339
2026-12-02 08:38:08 UTC  CROP  P15 P15_c01.jpg scan_box=455,570,699,669 size=700x284
2026-12-02 08:38:08 UTC  CROP  P16 P16_c01.jpg scan_box=539,606,805,682 size=700x200
2026-12-02 08:38:08 UTC  CROP  P17 P17_c01.jpg scan_box=219,592,766,866 size=700x351
2026-12-02 08:38:09 UTC  CROP  P17 P17_c02.jpg scan_box=202,770,788,1086 size=700x377
2026-12-02 08:38:09 UTC  CROP  P17 P17_c03.jpg scan_box=467,617,1008,863 size=700x318
2026-12-02 08:38:09 UTC  CROP  P18 P18_c01.jpg scan_box=109,769,354,1053 size=604x700
2026-12-02 08:38:09 UTC  CROP  P18 P18_c02.jpg scan_box=887,694,1262,830 size=700x254
2026-12-02 08:38:09 UTC  CROP  P19 P19_c01.jpg scan_box=850,815,1150,934 size=700x278
2026-12-02 08:38:10 UTC  CROP  P20 P20_c01.jpg scan_box=839,929,1187,1019 size=700x181
2026-12-02 08:38:10 UTC  CROP  P21 P21_c01.jpg scan_box=1085,993,1192,1040 size=700x307
2026-12-02 08:38:10 UTC  CROP  P22 P22_c01.jpg scan_box=116,1054,300,1164 size=700x418
2026-12-02 08:38:10 UTC  CROP  P23 P23_c01.jpg scan_box=260,1034,699,1193 size=700x254
2026-12-02 08:38:11 UTC  CROP  P24 P24_c01.jpg scan_box=800,999,1299,1129 size=700x182
2026-12-02 08:38:11 UTC  CROP  P25 P25_c01.jpg scan_box=749,1042,1282,1173 size=700x172 on=M01
2026-12-02 08:38:11 UTC  CROP  P26 P26_c01.jpg scan_box=1099,1088,1278,1183 size=700x372 on=M01
2026-12-02 08:38:11 UTC  CROP  P27 P27_c01.jpg scan_box=18,1405,269,1755 size=502x700 on=M01
2026-12-02 08:38:11 UTC  CROP  P28 P28_c01.jpg scan_box=232,1189,662,1493 size=700x495 on=M01
2026-12-02 08:38:12 UTC  CROP  P28 P28_c02.jpg scan_box=539,1224,1015,1497 size=700x401 on=M01
2026-12-02 08:38:12 UTC  CROP  P28 P28_c03.jpg scan_box=231,1418,734,1763 size=700x480 on=M01
2026-12-02 08:38:12 UTC  CROP  P28 P28_c04.jpg scan_box=620,1418,1041,1763 size=700x574 on=M01
2026-12-02 08:38:12 UTC  CROP  P29 P29_c01.jpg scan_box=993,1140,1290,1390 size=700x589 on=M01
2026-12-02 08:38:12 UTC  CROP  P30 P30_c01.jpg scan_box=969,1337,1178,1420 size=700x278 on=M01
2026-12-02 08:38:13 UTC  CROP  P31 P31_c01.jpg scan_box=978,1379,1127,1464 size=700x399 on=M01
2026-12-02 08:38:13 UTC  CROP  P32 P32_c01.jpg scan_box=1024,1412,1300,1517 size=700x266 on=M01
2026-12-02 08:38:13 UTC  CROP  P33 P33_c01.jpg scan_box=17,589,91,1102 size=101x700
2026-12-02 08:38:13 UTC  CROP  P34 P34_c01.jpg scan_box=18,1186,185,1481 size=396x700 on=M01
2026-12-02 08:38:13 UTC  CROP  P35 P35_c01.jpg scan_box=983,1482,1302,1755 size=700x599 on=M01
2026-12-02 08:38:44 UTC  CROP  P11 P11_c02.jpg scan_box=329,541,477,616 size=700x355
2026-12-02 08:40:02 UTC  READINGS  places=35 letters=67 seen_sha256=45dbdafd8498cba5e41fb98a68cc5dc1345c8c162a1c380b480a0aba613a48c7
2026-12-02 08:41:47 UTC  CROP  X01 X01_c01.jpg scan_box=1002,1017,1359,1205 size=700x369 on=page.jpg
2026-12-02 08:42:24 UTC  CROP  X02 X02_c01.jpg scan_box=847,1013,1112,1101 size=700x232 on=G01
2026-12-02 08:45:13 UTC  APPLY  places=35 changed=12 page_sha256=9c6f99f3978955a366337f422bd593aee3349e315a66e84007f72507edc466d5 answers_sha256=b247aa6c16ba70e8757bfde848e7be9371ccec33f798dd61aa4fe53fdd9a5c19 unknown_commands=1
2026-12-02 08:45:13 UTC  DONE  all conditions hold
2026-12-02 09:14:07 UTC  DONE  all conditions hold
```
