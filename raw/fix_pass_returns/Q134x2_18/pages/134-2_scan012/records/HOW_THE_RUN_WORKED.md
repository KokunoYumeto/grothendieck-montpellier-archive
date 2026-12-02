# How the run worked: Q134x2_18_134-2_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_18_134-2_012

Page: cote 134-2, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 13:06:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |

Changed without a close-up: P09 (none (G03 x1.00)).

## The log

```
2026-12-02 12:48:48 UTC  PLACES  places=17 pictures=5 his=10 placed_by_map=20
2026-12-02 12:50:37 UTC  CROP  P01 P01_c01.jpg scan_box=954,89,1019,144 size=700x592
2026-12-02 12:50:37 UTC  CROP  P02 P02_c01.jpg scan_box=816,258,1057,316 size=700x168
2026-12-02 12:50:38 UTC  CROP  P03 P03_c01.jpg scan_box=1209,363,1369,469 size=700x464
2026-12-02 12:50:38 UTC  CROP  P03 P03_c02.jpg scan_box=1370,392,1462,455 size=700x479
2026-12-02 12:50:39 UTC  CROP  P04 P04_c01.jpg scan_box=834,442,915,509 size=700x579
2026-12-02 12:50:39 UTC  CROP  P05 P05_c01.jpg scan_box=1423,506,1557,564 size=700x303
2026-12-02 12:50:39 UTC  CROP  P06 P06_c01.jpg scan_box=1559,499,1643,560 size=700x508
2026-12-02 12:50:40 UTC  CROP  P07 P07_c01.jpg scan_box=364,540,890,623 size=700x110
2026-12-02 12:50:40 UTC  CROP  P08 P08_c01.jpg scan_box=913,614,1007,678 size=700x477
2026-12-02 12:50:41 UTC  CROP  P08 P08_c02.jpg scan_box=1045,619,1208,682 size=700x271
2026-12-02 12:50:41 UTC  CROP  P10 P10_c01.jpg scan_box=892,795,981,859 size=700x503
2026-12-02 12:50:41 UTC  CROP  P11 P11_c01.jpg scan_box=1006,813,1089,865 size=700x439
2026-12-02 12:50:42 UTC  CROP  P14 P14_c01.jpg scan_box=638,987,718,1056 size=700x604
2026-12-02 12:50:42 UTC  CROP  P15 P15_c01.jpg scan_box=873,1004,952,1056 size=700x461
2026-12-02 12:50:43 UTC  CROP  P16 P16_c01.jpg scan_box=1471,1096,1679,1192 size=700x323 on=page.jpg
2026-12-02 12:50:43 UTC  CROP  P17 P17_c01.jpg scan_box=1454,1166,1664,1242 size=700x253
2026-12-02 12:50:43 UTC  CROP  P18 P18_c01.jpg scan_box=1454,1238,1681,1323 size=700x262
2026-12-02 12:50:43 UTC  CROP  P20 P20_c01.jpg scan_box=1443,1410,1659,1471 size=700x198
2026-12-02 12:52:47 UTC  CROP  P20 P20_c02.jpg scan_box=1500,1416,1593,1466 size=700x376
2026-12-02 12:52:47 UTC  CROP  X01 X01_c01.jpg scan_box=353,137,552,192 size=700x193 on=G01
2026-12-02 12:53:39 UTC  READINGS  places=17 letters=33 seen_sha256=19a0c970070ddd3daf6dc5677fc714b277d992092f5aaeee324a65c9a0a0d34a
2026-12-02 12:58:39 UTC  APPLY  places=17 changed=11 page_sha256=f317f2e38cf3c75478b04bf3b02e5589956a7038c4b945d623eb6ff3200acc5c answers_sha256=48e58721aef8d1cd26e20a8d5f926d2a98a6534dc986fdca09fbc923e3a93b92 unknown_commands=0
2026-12-02 12:58:39 UTC  DONE-NOT-YET  4 missing
2026-12-02 12:58:54 UTC  CROP  X02 X02_c01.jpg scan_box=230,58,364,155 size=700x507 on=G01
2026-12-02 12:58:55 UTC  CROP  X03 X03_c01.jpg scan_box=223,717,375,845 size=700x589 on=page.jpg
2026-12-02 12:58:55 UTC  CROP  X04 X04_c01.jpg scan_box=243,1395,364,1479 size=700x486 on=G05
2026-12-02 12:58:55 UTC  CROP  X05 X05_c01.jpg scan_box=223,1487,375,1615 size=700x589 on=page.jpg
2026-12-02 12:59:15 UTC  APPLY  places=17 changed=11 page_sha256=f317f2e38cf3c75478b04bf3b02e5589956a7038c4b945d623eb6ff3200acc5c answers_sha256=48e58721aef8d1cd26e20a8d5f926d2a98a6534dc986fdca09fbc923e3a93b92 unknown_commands=0
2026-12-02 12:59:15 UTC  DONE  all conditions hold
2026-12-02 13:04:00 UTC  APPLY  places=17 changed=12 page_sha256=7e18fbb42b9f2e5908e406c477e1722c796390a1124cb33c160619f694d8a15f answers_sha256=3fe5dbac45ca59179f76c6a9cbc9b37dda80d32729a815ff81bd746435f41969 unknown_commands=2
2026-12-02 13:04:00 UTC  DONE  all conditions hold
2026-12-02 13:04:33 UTC  APPLY  places=17 changed=12 page_sha256=ccce6ad53a82aed77a0b5a2e6ab5acc75afac9da613ba43155df6c2132050b02 answers_sha256=d25d69e61ac1080512e2c3198deaff12995a8086765d4c2284b81e8d4c39f2f3 unknown_commands=0
2026-12-02 13:04:33 UTC  DONE  all conditions hold
2026-12-02 13:06:40 UTC  DONE  all conditions hold
```
