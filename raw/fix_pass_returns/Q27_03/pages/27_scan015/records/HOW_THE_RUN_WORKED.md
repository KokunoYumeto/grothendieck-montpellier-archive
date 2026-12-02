# How the run worked: Q27_03_27_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_03_27_015

Page: cote 27, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:50 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=34
2026-12-02 12:39:54 UTC  CROP  P01 P01_c01.jpg scan_box=178,26,270,121 size=678x700 on=page.jpg
2026-12-02 12:39:55 UTC  CROP  P02 P02_c01.jpg scan_box=1348,60,1457,133 size=700x469
2026-12-02 12:39:55 UTC  CROP  P08 P08_c01.jpg scan_box=888,367,1085,452 size=700x302
2026-12-02 12:39:55 UTC  CROP  P10 P10_c01.jpg scan_box=474,428,858,520 size=700x168
2026-12-02 12:39:56 UTC  CROP  P11 P11_c01.jpg scan_box=480,493,666,587 size=700x354
2026-12-02 12:39:56 UTC  CROP  P12 P12_c01.jpg scan_box=1063,423,1649,560 size=700x164
2026-12-02 12:39:57 UTC  CROP  P14 P14_c01.jpg scan_box=1465,569,1562,641 size=700x520
2026-12-02 12:39:57 UTC  CROP  P17 P17_c01.jpg scan_box=387,713,923,823 size=700x144
2026-12-02 12:39:57 UTC  CROP  P18 P18_c01.jpg scan_box=858,945,1491,1019 size=700x82 on=G02
2026-12-02 12:39:58 UTC  CROP  P19 P19_c01.jpg scan_box=432,1132,587,1211 size=700x357
2026-12-02 12:39:59 UTC  CROP  P20 P20_c01.jpg scan_box=850,1264,1411,1374 size=700x137
2026-12-02 12:39:59 UTC  CROP  P21 P21_c01.jpg scan_box=250,1544,329,1626 size=674x700
2026-12-02 12:40:00 UTC  CROP  P22 P22_c01.jpg scan_box=796,1527,1049,1639 size=700x310
2026-12-02 12:40:00 UTC  CROP  P22 P22_c02.jpg scan_box=1087,1527,1458,1623 size=700x181
2026-12-02 12:40:01 UTC  CROP  P23 P23_c01.jpg scan_box=847,1601,1103,1684 size=700x227
2026-12-02 12:40:02 UTC  CROP  P27 P27_c01.jpg scan_box=924,1798,1475,1883 size=700x108
2026-12-02 12:40:02 UTC  CROP  P28 P28_c01.jpg scan_box=377,1863,673,1964 size=700x239
2026-12-02 12:40:03 UTC  CROP  P29 P29_c01.jpg scan_box=550,1902,835,1996 size=700x231
2026-12-02 12:40:04 UTC  CROP  P29 P29_c02.jpg scan_box=873,1891,1146,1978 size=700x223
2026-12-02 12:40:05 UTC  CROP  P30 P30_c01.jpg scan_box=949,1971,1420,2035 size=700x95
2026-12-02 12:40:06 UTC  CROP  P31 P31_c01.jpg scan_box=1468,1945,1582,2020 size=700x461
2026-12-02 12:40:06 UTC  CROP  P33 P33_c01.jpg scan_box=1211,2027,1421,2096 size=700x230
2026-12-02 12:42:06 UTC  CROP  P17 P17_c02.jpg scan_box=1000,718,1651,805 size=700x94
2026-12-02 12:42:06 UTC  CROP  P20 P20_c02.jpg scan_box=429,1268,543,1363 size=700x583
2026-12-02 12:42:06 UTC  CROP  X01 X01_c01.jpg scan_box=1238,2011,1519,2081 size=700x174 on=G06
2026-12-02 12:42:46 UTC  READINGS  places=20 letters=38 seen_sha256=71462c8f47d927fca6f17d267b0833c63acc916ba76838249554bc6918b5f478
2026-12-02 12:44:53 UTC  CROP  P18 P18_c02.jpg scan_box=300,1072,661,1151 size=700x153
2026-12-02 12:47:31 UTC  APPLY  places=20 changed=11 page_sha256=dca96268e197ccc544625d56b6b336d0df833d7f5476c729b875ca4d7a173a9d answers_sha256=cadd71a366519a2677844ddd64483e214e2abd2aafee20a0fbe1ecef87205f79 unknown_commands=0
2026-12-02 12:47:31 UTC  DONE  all conditions hold
2026-12-02 13:11:58 UTC  DONE  all conditions hold
```
