# How the run worked: Q149s_02_149_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_02_149_036

Page: cote 149, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:03 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=16
2026-12-02 15:59:07 UTC  CROP  P01 P01_c01.jpg scan_box=1105,594,1329,687 size=700x291
2026-12-02 15:59:08 UTC  CROP  P02 P02_c01.jpg scan_box=460,856,599,934 size=700x393
2026-12-02 15:59:08 UTC  CROP  P03 P03_c01.jpg scan_box=991,909,1113,993 size=700x482
2026-12-02 15:59:08 UTC  CROP  P04 P04_c01.jpg scan_box=659,1221,954,1321 size=700x237
2026-12-02 15:59:08 UTC  CROP  P05 P05_c01.jpg scan_box=1253,1196,1355,1308 size=638x700
2026-12-02 15:59:08 UTC  CROP  P06 P06_c01.jpg scan_box=1421,1211,1495,1292 size=640x700
2026-12-02 15:59:08 UTC  CROP  P07 P07_c01.jpg scan_box=862,1416,1143,1539 size=700x306
2026-12-02 15:59:09 UTC  CROP  P08 P08_c01.jpg scan_box=1303,1418,1403,1518 size=700x700
2026-12-02 15:59:09 UTC  CROP  P09 P09_c01.jpg scan_box=836,1503,957,1599 size=700x555
2026-12-02 15:59:09 UTC  CROP  P10 P10_c01.jpg scan_box=1266,1521,1349,1606 size=684x700
2026-12-02 15:59:09 UTC  CROP  P11 P11_c01.jpg scan_box=1216,1454,1649,1590 size=700x220
2026-12-02 15:59:09 UTC  CROP  P12 P12_c01.jpg scan_box=744,1654,835,1745 size=700x700
2026-12-02 15:59:09 UTC  CROP  P13 P13_c01.jpg scan_box=285,1773,386,1864 size=700x631
2026-12-02 15:59:09 UTC  CROP  P14 P14_c01.jpg scan_box=1148,1713,1346,1798 size=700x301
2026-12-02 15:59:10 UTC  CROP  P15 P15_c01.jpg scan_box=1119,1830,1243,1921 size=700x514
2026-12-02 15:59:10 UTC  CROP  P16 P16_c01.jpg scan_box=945,1930,1468,2095 size=700x221
2026-12-02 15:59:10 UTC  CROP  P18 P18_c01.jpg scan_box=11,884,301,1268 size=529x700
2026-12-02 15:59:10 UTC  CROP  P18 P18_c02.jpg scan_box=11,1384,349,1900 size=459x700
2026-12-02 15:59:10 UTC  CROP  X01 X01_c01.jpg scan_box=1272,1516,1516,1603 size=700x250 on=G02
2026-12-02 16:01:15 UTC  READINGS  places=18 letters=34 seen_sha256=33879c7c303a05d7baec62514ac4c33bc55d02a63059c187e773456f3d9cc1fa
2026-12-02 16:03:44 UTC  CROP  P18 P18_c03.jpg scan_box=0,1771,323,2174 size=561x700 on=page.jpg
2026-12-02 16:26:24 UTC  APPLY  places=18 changed=5 page_sha256=9cd9c2be1ed1b88f7f2fc095df55f549580fb2035101272125542623b0776732 answers_sha256=3a77d265cba1e439a0cf179e0af9875ecb7b6f412dd4ad463966c83f9a64f330 unknown_commands=0
2026-12-02 16:26:24 UTC  DONE  all conditions hold
2026-12-02 16:27:45 UTC  DONE  all conditions hold
```
