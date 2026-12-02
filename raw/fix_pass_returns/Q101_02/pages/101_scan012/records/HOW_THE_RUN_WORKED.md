# How the run worked: Q101_02_101_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_02_101_012

Page: cote 101, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:32 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=33
2026-12-02 11:42:17 UTC  CROP  P02 P02_c01.jpg scan_box=687,192,1025,258 size=700x137
2026-12-02 11:42:17 UTC  CROP  P02 P02_c02.jpg scan_box=781,254,999,319 size=700x209
2026-12-02 11:42:18 UTC  CROP  P03 P03_c01.jpg scan_box=391,251,482,301 size=700x385
2026-12-02 11:42:18 UTC  CROP  P04 P04_c01.jpg scan_box=542,315,644,383 size=700x467
2026-12-02 11:42:18 UTC  CROP  P04 P04_c02.jpg scan_box=781,323,912,378 size=700x294
2026-12-02 11:42:18 UTC  CROP  P04 P04_c03.jpg scan_box=1197,325,1466,446 size=700x315
2026-12-02 11:42:19 UTC  CROP  P05 P05_c01.jpg scan_box=735,443,849,499 size=700x344
2026-12-02 11:42:19 UTC  CROP  P06 P06_c01.jpg scan_box=616,510,724,637 size=595x700
2026-12-02 11:42:19 UTC  CROP  P06 P06_c02.jpg scan_box=1108,511,1449,583 size=700x148
2026-12-02 11:42:19 UTC  CROP  P07 P07_c01.jpg scan_box=391,680,512,742 size=700x359
2026-12-02 11:42:19 UTC  CROP  P08 P08_c01.jpg scan_box=646,738,796,889 size=695x700
2026-12-02 11:42:20 UTC  CROP  P11 P11_c01.jpg scan_box=1340,937,1435,996 size=700x435
2026-12-02 11:42:20 UTC  CROP  P12 P12_c01.jpg scan_box=469,1022,672,1086 size=700x221
2026-12-02 11:42:20 UTC  CROP  P15 P15_c01.jpg scan_box=1393,1061,1575,1142 size=700x312
2026-12-02 11:42:20 UTC  CROP  P18 P18_c01.jpg scan_box=669,1241,802,1310 size=700x363
2026-12-02 11:42:20 UTC  CROP  P19 P19_c01.jpg scan_box=1369,1239,1483,1302 size=700x387
2026-12-02 11:42:20 UTC  CROP  P20 P20_c01.jpg scan_box=1134,1311,1343,1381 size=700x234
2026-12-02 11:42:21 UTC  CROP  P21 P21_c01.jpg scan_box=505,1399,585,1477 size=700x682
2026-12-02 11:42:21 UTC  CROP  P22 P22_c01.jpg scan_box=929,1391,1162,1513 size=700x367
2026-12-02 11:42:21 UTC  CROP  P22 P22_c02.jpg scan_box=1184,1402,1462,1513 size=700x279
2026-12-02 11:42:21 UTC  CROP  P24 P24_c01.jpg scan_box=983,1519,1498,1625 size=700x144
2026-12-02 11:42:22 UTC  CROP  P26 P26_c01.jpg scan_box=1169,1633,1363,1710 size=700x278
2026-12-02 11:42:22 UTC  CROP  P31 P31_c01.jpg scan_box=1297,1858,1406,1920 size=700x398
2026-12-02 11:44:53 UTC  READINGS  places=19 letters=37 seen_sha256=fb6c924ca5044b310f705a4515f8641180391963b3741c26ec49df7eb2aba059
2026-12-02 11:47:47 UTC  CROP  P04 P04_c04.jpg scan_box=1457,314,1629,406 size=700x374
2026-12-02 11:47:48 UTC  CROP  P22 P22_c03.jpg scan_box=1309,1457,1416,1518 size=700x399
2026-12-02 11:47:48 UTC  CROP  P24 P24_c02.jpg scan_box=1401,1503,1534,1585 size=700x432
2026-12-02 11:51:23 UTC  APPLY  places=19 changed=9 page_sha256=c874b810ab7bec85ca3cc0a1f05ff0d69afc030e54411fdca36641251debc69b answers_sha256=284f274a4ab2235403d685bbc9db388439e0c28a1acf20db9983b4fd9752f113 unknown_commands=0
2026-12-02 11:51:23 UTC  DONE  all conditions hold
2026-12-02 12:18:02 UTC  APPLY  places=19 changed=9 page_sha256=c874b810ab7bec85ca3cc0a1f05ff0d69afc030e54411fdca36641251debc69b answers_sha256=5b95067e0a2c5bee01beccfde87ddd5843f8210984c40f5c34da58d896bb592f unknown_commands=0
2026-12-02 12:18:02 UTC  DONE  all conditions hold
2026-12-02 12:19:20 UTC  DONE  all conditions hold
```
