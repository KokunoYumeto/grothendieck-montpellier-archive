# How the run worked: Q84_21_84_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_21_84_166

Page: cote 84, scan 166. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 13 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: P19 (none (G03 x0.68)), P21 (none (G03 x0.68)).

## The log

```
2026-12-02 08:36:38 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=23
2026-12-02 08:40:07 UTC  CROP  P01 P01_c01.jpg scan_box=1115,149,1271,217 size=700x305
2026-12-02 08:40:07 UTC  CROP  P01 P01_c02.jpg scan_box=807,632,1081,730 size=700x250 on=G02
2026-12-02 08:40:08 UTC  CROP  P01 P01_c03.jpg scan_box=1351,720,1646,798 size=700x185 on=G02
2026-12-02 08:40:08 UTC  CROP  P02 P02_c01.jpg scan_box=1119,881,1788,1003 size=700x128
2026-12-02 08:40:08 UTC  CROP  P03 P03_c01.jpg scan_box=1499,937,1951,1012 size=700x116
2026-12-02 08:40:08 UTC  CROP  P04 P04_c01.jpg scan_box=186,1101,313,1158 size=700x314
2026-12-02 08:40:08 UTC  CROP  P06 P06_c01.jpg scan_box=1121,991,1307,1096 size=700x395
2026-12-02 08:40:09 UTC  CROP  P07 P07_c01.jpg scan_box=1342,1017,1430,1096 size=700x628
2026-12-02 08:40:09 UTC  CROP  P09 P09_c01.jpg scan_box=372,1116,642,1239 size=700x319
2026-12-02 08:40:09 UTC  CROP  P11 P11_c01.jpg scan_box=1417,1116,1482,1187 size=641x700
2026-12-02 08:40:09 UTC  CROP  P12 P12_c01.jpg scan_box=1690,1077,1867,1192 size=700x455
2026-12-02 08:40:09 UTC  CROP  P14 P14_c01.jpg scan_box=830,1209,1048,1317 size=700x347
2026-12-02 08:40:09 UTC  CROP  P15 P15_c01.jpg scan_box=1270,1188,1660,1287 size=700x178
2026-12-02 08:40:10 UTC  CROP  P16 P16_c01.jpg scan_box=1786,1175,1978,1261 size=700x314 on=G02
2026-12-02 08:40:10 UTC  CROP  P17 P17_c01.jpg scan_box=432,1311,698,1391 size=700x211
2026-12-02 08:40:10 UTC  CROP  P18 P18_c01.jpg scan_box=915,1299,1078,1376 size=700x331
2026-12-02 08:40:10 UTC  CROP  P20 P20_c01.jpg scan_box=1940,1295,2332,1406 size=700x198
2026-12-02 08:40:10 UTC  CROP  P22 P22_c01.jpg scan_box=670,1513,1118,1616 size=700x161 on=G04
2026-12-02 08:40:10 UTC  CROP  P23 P23_c01.jpg scan_box=1377,1419,1602,1489 size=700x218
2026-12-02 08:40:11 UTC  CROP  P23 P23_c02.jpg scan_box=1458,1571,1646,1670 size=700x369
2026-12-02 08:43:31 UTC  CROP  P01 P01_c04.jpg scan_box=1298,217,1590,291 size=700x177
2026-12-02 08:43:31 UTC  CROP  P25 P25_c01.jpg scan_box=1794,718,2362,848 size=700x160 on=G02
2026-12-02 08:43:31 UTC  CROP  P27 P27_c01.jpg scan_box=2051,1394,2321,1581 size=700x485 on=G04
2026-12-02 08:45:53 UTC  CROP  P11 P11_c02.jpg scan_box=1348,1118,1411,1190 size=612x700
2026-12-02 08:46:42 UTC  READINGS  places=22 letters=39 seen_sha256=694c8e72a407ada282dc831a5648a9db59c29e16426518fe2b2a29ef04cbfcad
2026-12-02 08:51:07 UTC  CROP  P25 P25_c02.jpg scan_box=2055,1395,2321,1577 size=700x479 on=G04
2026-12-02 08:59:14 UTC  APPLY  places=22 changed=18 page_sha256=333fd3f680d7e1e79440d4d71ecb61a86b52a00ba270f24de339c09e588fb282 answers_sha256=38e605c5929097337b4e5cf57bb3fcfaf86e0dfe88a8807ecfd27361f79e0343 unknown_commands=0
2026-12-02 08:59:14 UTC  DONE  all conditions hold
2026-12-02 09:01:14 UTC  DONE  all conditions hold
```
