# How the run worked: Q111_01_111_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_01_111_002

Page: cote 111, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:18:32 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=47
2026-12-02 08:20:11 UTC  CROP  P01 P01_c01.jpg scan_box=1204,240,1409,314 size=700x253
2026-12-02 08:20:11 UTC  CROP  P02 P02_c01.jpg scan_box=1233,327,1488,391 size=700x176
2026-12-02 08:20:11 UTC  CROP  P03 P03_c01.jpg scan_box=372,404,492,460 size=700x327
2026-12-02 08:20:11 UTC  CROP  P04 P04_c01.jpg scan_box=1083,406,1232,459 size=700x249
2026-12-02 08:20:11 UTC  CROP  P06 P06_c01.jpg scan_box=200,543,572,610 size=700x126
2026-12-02 08:20:11 UTC  CROP  P07 P07_c01.jpg scan_box=659,545,831,607 size=700x252
2026-12-02 08:20:12 UTC  CROP  P08 P08_c01.jpg scan_box=277,623,483,678 size=700x187
2026-12-02 08:20:12 UTC  CROP  P09 P09_c01.jpg scan_box=197,686,277,742 size=700x490
2026-12-02 08:20:12 UTC  CROP  P11 P11_c01.jpg scan_box=198,754,355,818 size=700x285
2026-12-02 08:20:12 UTC  CROP  P12 P12_c01.jpg scan_box=484,750,558,815 size=700x615
2026-12-02 08:20:12 UTC  CROP  P15 P15_c01.jpg scan_box=1170,813,1305,900 size=700x451
2026-12-02 08:20:13 UTC  CROP  P16 P16_c01.jpg scan_box=1310,823,1464,893 size=700x318
2026-12-02 08:20:13 UTC  CROP  P17 P17_c01.jpg scan_box=1525,833,1614,904 size=700x558
2026-12-02 08:20:13 UTC  CROP  P21 P21_c01.jpg scan_box=729,976,821,1036 size=700x457
2026-12-02 08:20:13 UTC  CROP  P23 P23_c01.jpg scan_box=1450,1042,1614,1103 size=700x260
2026-12-02 08:20:13 UTC  CROP  P26 P26_c01.jpg scan_box=1208,1108,1385,1205 size=700x384
2026-12-02 08:20:13 UTC  CROP  P26 P26_c02.jpg scan_box=1379,1103,1633,1208 size=700x289
2026-12-02 08:20:14 UTC  CROP  P27 P27_c01.jpg scan_box=1468,1191,1669,1248 size=700x199
2026-12-02 08:20:14 UTC  CROP  P28 P28_c01.jpg scan_box=513,1268,679,1321 size=700x223
2026-12-02 08:20:14 UTC  CROP  P31 P31_c01.jpg scan_box=282,1404,457,1464 size=700x240
2026-12-02 08:20:14 UTC  CROP  P32 P32_c01.jpg scan_box=657,1378,933,1458 size=700x203
2026-12-02 08:20:14 UTC  CROP  P33 P33_c01.jpg scan_box=897,1378,996,1462 size=700x594
2026-12-02 08:20:14 UTC  CROP  P34 P34_c01.jpg scan_box=1144,1363,1400,1454 size=700x249
2026-12-02 08:20:14 UTC  CROP  P36 P36_c01.jpg scan_box=1566,1556,1686,1604 size=700x280
2026-12-02 08:20:15 UTC  CROP  P39 P39_c01.jpg scan_box=1391,1627,1669,1683 size=700x141
2026-12-02 08:20:15 UTC  CROP  P44 P44_c01.jpg scan_box=1617,1762,1686,1818 size=700x568
2026-12-02 08:20:15 UTC  CROP  P47 P47_c01.jpg scan_box=1311,1912,1411,1969 size=700x399
2026-12-02 08:21:37 UTC  READINGS  places=26 letters=49 seen_sha256=26feefb2184b29dab5934f633edd89ff368adb903db07d7f266fe7a4ed6294f0
2026-12-02 08:29:16 UTC  CROP  P34 P34_c02.jpg scan_box=1359,1410,1686,1464 size=700x116
2026-12-02 08:29:17 UTC  CROP  P18 P18_c01.jpg scan_box=631,890,756,956 size=700x370 on=G02
2026-12-02 08:30:47 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 08:31:09 UTC  APPLY  places=26 changed=13 page_sha256=a28d92b909b441c087ec3c6a87d5f1fd5996bb7016280f02f39083f68e90ce35 answers_sha256=704da301c49e330df211b9ae75e3c33ee68a5a527152011e6783fd6b4f04e3da unknown_commands=0
2026-12-02 08:31:09 UTC  DONE  all conditions hold
2026-12-02 09:01:27 UTC  DONE  all conditions hold
2026-12-02 09:03:33 UTC  DONE  all conditions hold
```
