# How the run worked: Q131_02_131_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_02_131_017

Page: cote 131, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 11 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 12 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| changed, without a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: P25 (none (G05 x0.92)), P27 (none (G05 x0.92)).

## The log

```
2026-12-02 08:48:13 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=31
2026-12-02 08:49:54 UTC  CROP  P01 P01_c01.jpg scan_box=723,77,910,156 size=700x296
2026-12-02 08:49:54 UTC  CROP  P02 P02_c01.jpg scan_box=920,102,1283,170 size=700x131
2026-12-02 08:49:54 UTC  CROP  P05 P05_c01.jpg scan_box=505,469,730,538 size=700x215
2026-12-02 08:49:55 UTC  CROP  P06 P06_c01.jpg scan_box=1483,467,1619,531 size=700x329
2026-12-02 08:49:55 UTC  CROP  P07 P07_c01.jpg scan_box=561,542,744,586 size=700x168
2026-12-02 08:49:55 UTC  CROP  P08 P08_c01.jpg scan_box=309,786,584,849 size=700x160
2026-12-02 08:49:55 UTC  CROP  P09 P09_c01.jpg scan_box=1343,791,1464,852 size=700x353
2026-12-02 08:49:55 UTC  CROP  P10 P10_c01.jpg scan_box=1465,791,1517,847 size=650x700
2026-12-02 08:49:55 UTC  CROP  P11 P11_c01.jpg scan_box=303,848,549,922 size=700x211
2026-12-02 08:49:56 UTC  CROP  P12 P12_c01.jpg scan_box=445,932,695,998 size=700x185
2026-12-02 08:49:56 UTC  CROP  P13 P13_c01.jpg scan_box=217,983,273,1034 size=700x638
2026-12-02 08:49:56 UTC  CROP  P14 P14_c01.jpg scan_box=381,1108,864,1163 size=700x80
2026-12-02 08:49:56 UTC  CROP  P15 P15_c01.jpg scan_box=987,1108,1297,1171 size=700x142
2026-12-02 08:49:56 UTC  CROP  P16 P16_c01.jpg scan_box=399,1158,475,1201 size=700x396
2026-12-02 08:49:57 UTC  CROP  P17 P17_c01.jpg scan_box=656,1150,956,1212 size=700x145
2026-12-02 08:49:57 UTC  CROP  P18 P18_c01.jpg scan_box=763,1192,952,1242 size=700x185
2026-12-02 08:49:57 UTC  CROP  P20 P20_c01.jpg scan_box=741,1229,936,1287 size=700x208
2026-12-02 08:49:57 UTC  CROP  P21 P21_c01.jpg scan_box=1413,1214,1610,1311 size=700x345
2026-12-02 08:49:57 UTC  CROP  P23 P23_c01.jpg scan_box=879,1267,1064,1358 size=700x344
2026-12-02 08:49:57 UTC  CROP  P24 P24_c01.jpg scan_box=912,1395,1065,1457 size=700x284
2026-12-02 08:49:58 UTC  CROP  P26 P26_c01.jpg scan_box=967,1468,1072,1526 size=700x387
2026-12-02 08:49:58 UTC  CROP  P28 P28_c01.jpg scan_box=1247,1553,1326,1612 size=700x523
2026-12-02 08:49:58 UTC  CROP  P29 P29_c01.jpg scan_box=909,1694,1052,1747 size=700x259
2026-12-02 08:49:58 UTC  CROP  P31 P31_c01.jpg scan_box=527,1941,898,2024 size=700x157
2026-12-02 08:51:29 UTC  READINGS  places=26 letters=52 seen_sha256=107d54cd77d1995f5ec7475f9b964f2367ecc64f052a3d1e6d5c211bcc9849a6
2026-12-02 08:54:08 UTC  CROP  P18 P18_c02.jpg scan_box=936,1177,1345,1241 size=700x110 on=G04
2026-12-02 08:54:08 UTC  CROP  P28 P28_c02.jpg scan_box=1192,1547,1470,1610 size=700x159 on=G05
2026-12-02 08:54:08 UTC  CROP  P29 P29_c02.jpg scan_box=653,1386,875,1444 size=700x183 on=G05
2026-12-02 08:54:09 UTC  CROP  X01 X01_c01.jpg scan_box=290,1307,616,1386 size=700x170 on=G04
2026-12-02 08:55:05 UTC  CROP  P18 P18_c03.jpg scan_box=931,1207,1352,1265 size=700x96 on=G04
2026-12-02 08:58:19 UTC  APPLY  places=26 changed=22 page_sha256=5baf56a5274f9d983c3948aa26f4d4771c6eae83ce59e163794a28a80575bb5b answers_sha256=8fe5a442c4cf847858b9671650edaeb3862daf44ec556a7aafe816a6756f29b0 unknown_commands=0
2026-12-02 08:58:19 UTC  DONE  all conditions hold
2026-12-02 09:01:55 UTC  APPLY  places=26 changed=22 page_sha256=5baf56a5274f9d983c3948aa26f4d4771c6eae83ce59e163794a28a80575bb5b answers_sha256=eb16fa8395b3506b4a7ccd5328e68a85220ee5b25309ce2b6d2273dabcfedefd unknown_commands=0
2026-12-02 09:01:55 UTC  DONE  all conditions hold
2026-12-02 09:05:03 UTC  DONE  all conditions hold
```
