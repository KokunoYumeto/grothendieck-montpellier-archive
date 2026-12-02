# How the run worked: Q1_36_1_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_36_1_005

Page: cote 1, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 12 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 16 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:13:53 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=42
2026-12-02 09:15:12 UTC  CROP  P01 P01_c01.jpg scan_box=682,162,955,243 size=700x208
2026-12-02 09:15:13 UTC  CROP  P05 P05_c01.jpg scan_box=729,314,920,443 size=700x473
2026-12-02 09:15:13 UTC  CROP  P05 P05_c02.jpg scan_box=995,312,1129,419 size=700x559
2026-12-02 09:15:13 UTC  CROP  P06 P06_c01.jpg scan_box=426,426,519,490 size=700x482
2026-12-02 09:15:13 UTC  CROP  P07 P07_c01.jpg scan_box=833,449,894,520 size=601x700
2026-12-02 09:15:13 UTC  CROP  P08 P08_c01.jpg scan_box=1159,499,1270,599 size=700x631
2026-12-02 09:15:13 UTC  CROP  P12 P12_c01.jpg scan_box=489,748,608,805 size=700x335
2026-12-02 09:15:14 UTC  CROP  P15 P15_c01.jpg scan_box=733,883,1183,967 size=700x131
2026-12-02 09:15:14 UTC  CROP  P18 P18_c01.jpg scan_box=351,1006,586,1083 size=700x229
2026-12-02 09:15:14 UTC  CROP  P20 P20_c01.jpg scan_box=736,1015,841,1081 size=700x440
2026-12-02 09:15:14 UTC  CROP  P22 P22_c01.jpg scan_box=356,1216,545,1283 size=700x248
2026-12-02 09:15:14 UTC  CROP  P23 P23_c01.jpg scan_box=1416,1246,1566,1288 size=700x196
2026-12-02 09:15:15 UTC  CROP  P26 P26_c01.jpg scan_box=1125,1306,1264,1373 size=700x337
2026-12-02 09:15:15 UTC  CROP  P29 P29_c01.jpg scan_box=1298,1511,1491,1582 size=700x258
2026-12-02 09:15:15 UTC  CROP  P33 P33_c01.jpg scan_box=879,1703,1037,1770 size=700x297
2026-12-02 09:15:15 UTC  CROP  P34 P34_c01.jpg scan_box=1324,1689,1387,1749 size=700x667
2026-12-02 09:15:15 UTC  CROP  P36 P36_c01.jpg scan_box=980,1786,1093,1837 size=700x316
2026-12-02 09:15:15 UTC  CROP  P39 P39_c01.jpg scan_box=652,1964,895,2033 size=700x199
2026-12-02 09:15:15 UTC  CROP  P42 P42_c01.jpg scan_box=540,2133,646,2199 size=700x436
2026-12-02 09:16:49 UTC  READINGS  places=27 letters=52 seen_sha256=7e58a49725510696783af0f6b5adebf8addd7e2f1f08cde451c82e305c0e2ef8
2026-12-02 09:19:03 UTC  CROP  X01 X01_c01.jpg scan_box=1250,101,1660,180 size=700x135 on=G01
2026-12-02 09:19:03 UTC  CROP  P29 P29_c02.jpg scan_box=934,1513,1207,1578 size=700x167
2026-12-02 09:19:03 UTC  CROP  P16 P16_c01.jpg scan_box=986,939,1278,1016 size=700x185
2026-12-02 09:19:03 UTC  CROP  P03 P03_c01.jpg scan_box=1464,199,1730,269 size=700x184
2026-12-02 09:19:03 UTC  CROP  P04 P04_c01.jpg scan_box=269,251,418,318 size=700x315
2026-12-02 09:19:04 UTC  CROP  P14 P14_c01.jpg scan_box=310,924,514,980 size=700x192
2026-12-02 09:19:04 UTC  CROP  X02 X02_c01.jpg scan_box=648,1970,884,2028 size=700x172 on=G04
2026-12-02 09:20:57 UTC  APPLY  places=27 changed=8 page_sha256=fce9fc488e553be1fc060a3f0343332c3c73cd08419f3d1c3116ae5f2ac41cfa answers_sha256=6fb8c5b74a9095864d6405274e8008e5e43b02621e8336d88f069c7bffeac7fa unknown_commands=0
2026-12-02 09:20:58 UTC  DONE  all conditions hold
2026-12-02 09:34:19 UTC  DONE  all conditions hold
```
