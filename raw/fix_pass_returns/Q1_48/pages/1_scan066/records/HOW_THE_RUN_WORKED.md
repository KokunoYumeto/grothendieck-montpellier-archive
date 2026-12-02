# How the run worked: Q1_48_1_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_48_1_066

Page: cote 1, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 36 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| HIS | 4 |
| INK | 9 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 36 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 35 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:03 UTC  PLACES  places=40 pictures=5 his=7 placed_by_map=44
2026-12-02 08:17:52 UTC  CROP  P01 P01_c01.jpg scan_box=248,34,849,129 size=700x111
2026-12-02 08:17:52 UTC  CROP  P02 P02_c01.jpg scan_box=398,111,498,187 size=700x532
2026-12-02 08:17:52 UTC  CROP  P03 P03_c01.jpg scan_box=495,122,610,190 size=700x414
2026-12-02 08:17:53 UTC  CROP  P04 P04_c01.jpg scan_box=679,131,910,192 size=700x185
2026-12-02 08:17:53 UTC  CROP  P06 P06_c01.jpg scan_box=267,299,672,367 size=700x118
2026-12-02 08:17:53 UTC  CROP  P07 P07_c01.jpg scan_box=949,292,1035,355 size=700x513
2026-12-02 08:17:53 UTC  CROP  P08 P08_c01.jpg scan_box=521,361,695,441 size=700x322
2026-12-02 08:17:53 UTC  CROP  P08 P08_c02.jpg scan_box=790,355,1020,445 size=700x274
2026-12-02 08:17:53 UTC  CROP  P09 P09_c01.jpg scan_box=1224,324,1635,446 size=700x208
2026-12-02 08:17:54 UTC  CROP  P12 P12_c01.jpg scan_box=693,432,829,485 size=700x273
2026-12-02 08:17:54 UTC  CROP  P13 P13_c01.jpg scan_box=1211,432,1360,498 size=700x310
2026-12-02 08:17:54 UTC  CROP  P14 P14_c01.jpg scan_box=472,470,1133,536 size=700x70
2026-12-02 08:17:54 UTC  CROP  P15 P15_c01.jpg scan_box=1292,600,1589,682 size=700x193
2026-12-02 08:17:54 UTC  CROP  P16 P16_c01.jpg scan_box=311,781,468,851 size=700x312
2026-12-02 08:17:54 UTC  CROP  P17 P17_c01.jpg scan_box=1376,780,1622,865 size=700x242
2026-12-02 08:17:54 UTC  CROP  P18 P18_c01.jpg scan_box=329,861,607,936 size=700x189
2026-12-02 08:17:55 UTC  CROP  P19 P19_c01.jpg scan_box=1396,861,1605,943 size=700x275
2026-12-02 08:17:55 UTC  CROP  P21 P21_c01.jpg scan_box=354,1052,510,1144 size=700x413
2026-12-02 08:17:55 UTC  CROP  P22 P22_c01.jpg scan_box=690,1052,851,1143 size=700x396
2026-12-02 08:17:55 UTC  CROP  P23 P23_c01.jpg scan_box=366,1150,453,1220 size=700x563
2026-12-02 08:17:55 UTC  CROP  P24 P24_c01.jpg scan_box=697,1236,1080,1303 size=700x122
2026-12-02 08:17:55 UTC  CROP  P25 P25_c01.jpg scan_box=389,1409,624,1478 size=700x206
2026-12-02 08:17:56 UTC  CROP  P28 P28_c01.jpg scan_box=667,1479,971,1552 size=700x168
2026-12-02 08:17:56 UTC  CROP  P32 P32_c01.jpg scan_box=1342,1633,1457,1706 size=700x444
2026-12-02 08:17:56 UTC  CROP  P33 P33_c01.jpg scan_box=1493,1631,1629,1723 size=700x474
2026-12-02 08:17:56 UTC  CROP  P34 P34_c01.jpg scan_box=905,1793,1041,1874 size=700x417
2026-12-02 08:17:56 UTC  CROP  P35 P35_c01.jpg scan_box=1147,1788,1308,1874 size=700x374
2026-12-02 08:17:56 UTC  CROP  P36 P36_c01.jpg scan_box=1319,1807,1411,1857 size=700x380
2026-12-02 08:17:57 UTC  CROP  P37 P37_c01.jpg scan_box=420,1880,616,1944 size=700x229
2026-12-02 08:17:57 UTC  CROP  P38 P38_c01.jpg scan_box=640,1880,993,1945 size=700x129
2026-12-02 08:17:57 UTC  CROP  P39 P39_c01.jpg scan_box=1273,1873,1589,1940 size=700x148
2026-12-02 08:17:57 UTC  CROP  P41 P41_c01.jpg scan_box=775,1951,965,2019 size=700x251
2026-12-02 08:17:57 UTC  CROP  P42 P42_c01.jpg scan_box=1371,1952,1580,2034 size=700x275
2026-12-02 08:17:58 UTC  CROP  P43 P43_c01.jpg scan_box=777,2027,986,2083 size=700x188
2026-12-02 08:17:58 UTC  CROP  P44 P44_c01.jpg scan_box=1083,2021,1304,2081 size=700x190
2026-12-02 08:19:12 UTC  READINGS  places=40 letters=80 seen_sha256=bbcdd94dbe1e8d138b013efd8c6121522ae976f26fc7676ffd17fcd76e0d8de5
2026-12-02 08:20:46 UTC  CROP  P06 P06_c02.jpg scan_box=885,201,1220,272 size=700x148
2026-12-02 08:20:47 UTC  CROP  X01 X01_c01.jpg scan_box=313,527,906,604 size=700x91 on=G01
2026-12-02 08:20:47 UTC  CROP  X02 X02_c01.jpg scan_box=698,857,928,943 size=700x262 on=G02
2026-12-02 08:20:47 UTC  CROP  P26 P26_c01.jpg scan_box=820,1411,1000,1481 size=700x272
2026-12-02 08:20:47 UTC  CROP  P10 P10_c01.jpg scan_box=198,425,370,488 size=700x256
2026-12-02 08:20:48 UTC  CROP  X03 X03_c01.jpg scan_box=620,1317,736,1373 size=700x338 on=G03
2026-12-02 08:22:47 UTC  APPLY  places=40 changed=2 page_sha256=e482fdcdb1f21e93ab8b72a41f4ccb0c25bf5c397653b57a9f0b57df83330a8d answers_sha256=8759c2de0ead1341dec394755036b29e29dbfb9206de6aa065f6a639bd314fbc unknown_commands=0
2026-12-02 08:22:47 UTC  DONE  all conditions hold
2026-12-02 08:53:29 UTC  DONE  all conditions hold
2026-12-02 08:55:36 UTC  DONE  all conditions hold
```
