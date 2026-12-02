# How the run worked: Q18_05_18_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_05_18_019

Page: cote 18, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 10:00:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 11 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 25 |
| medium | 2 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:42:03 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=27
2026-12-02 09:44:00 UTC  CROP  P01 P01_c01.jpg scan_box=654,103,837,169 size=700x252
2026-12-02 09:44:00 UTC  CROP  P02 P02_c01.jpg scan_box=1435,89,1505,166 size=636x700
2026-12-02 09:44:01 UTC  CROP  P03 P03_c01.jpg scan_box=282,281,473,360 size=700x290
2026-12-02 09:44:01 UTC  CROP  P04 P04_c01.jpg scan_box=498,363,799,477 size=700x265
2026-12-02 09:44:01 UTC  CROP  P04 P04_c02.jpg scan_box=794,380,1113,478 size=700x215
2026-12-02 09:44:01 UTC  CROP  P05 P05_c01.jpg scan_box=542,469,703,538 size=700x300
2026-12-02 09:44:01 UTC  CROP  P06 P06_c01.jpg scan_box=1465,451,1558,515 size=700x482
2026-12-02 09:44:02 UTC  CROP  P07 P07_c01.jpg scan_box=302,570,451,645 size=700x352
2026-12-02 09:44:02 UTC  CROP  P08 P08_c01.jpg scan_box=492,575,605,643 size=700x421
2026-12-02 09:44:02 UTC  CROP  P10 P10_c01.jpg scan_box=377,657,484,750 size=700x608
2026-12-02 09:44:02 UTC  CROP  P10 P10_c02.jpg scan_box=691,611,925,706 size=700x284
2026-12-02 09:44:02 UTC  CROP  P10 P10_c03.jpg scan_box=868,652,1228,763 size=700x216
2026-12-02 09:44:02 UTC  CROP  P11 P11_c01.jpg scan_box=1514,754,1640,845 size=700x506
2026-12-02 09:44:03 UTC  CROP  P11 P11_c02.jpg scan_box=311,901,607,998 size=700x229
2026-12-02 09:44:03 UTC  CROP  P12 P12_c01.jpg scan_box=655,913,727,978 size=700x632
2026-12-02 09:44:03 UTC  CROP  P13 P13_c01.jpg scan_box=782,899,1201,992 size=700x155
2026-12-02 09:44:03 UTC  CROP  P14 P14_c01.jpg scan_box=1291,918,1554,985 size=700x178
2026-12-02 09:44:03 UTC  CROP  P15 P15_c01.jpg scan_box=322,1022,603,1140 size=700x294
2026-12-02 09:44:04 UTC  CROP  P16 P16_c01.jpg scan_box=307,1176,416,1265 size=700x572
2026-12-02 09:44:04 UTC  CROP  P17 P17_c01.jpg scan_box=1145,1102,1551,1185 size=700x143
2026-12-02 09:44:04 UTC  CROP  P18 P18_c01.jpg scan_box=640,1224,829,1365 size=700x522
2026-12-02 09:44:04 UTC  CROP  P20 P20_c01.jpg scan_box=1175,1421,1253,1475 size=700x485
2026-12-02 09:44:04 UTC  CROP  P21 P21_c01.jpg scan_box=737,1505,859,1584 size=700x453
2026-12-02 09:44:05 UTC  CROP  P22 P22_c01.jpg scan_box=1197,1504,1334,1597 size=700x475
2026-12-02 09:44:05 UTC  CROP  P22 P22_c02.jpg scan_box=1337,1503,1626,1612 size=700x264
2026-12-02 09:44:05 UTC  CROP  P23 P23_c01.jpg scan_box=1188,1618,1445,1696 size=700x212
2026-12-02 09:44:05 UTC  CROP  P24 P24_c01.jpg scan_box=433,1722,516,1782 size=700x506
2026-12-02 09:44:05 UTC  CROP  P25 P25_c01.jpg scan_box=766,1698,891,1770 size=700x403
2026-12-02 09:44:06 UTC  CROP  P26 P26_c01.jpg scan_box=1035,1705,1162,1785 size=700x441
2026-12-02 09:44:06 UTC  CROP  P27 P27_c01.jpg scan_box=827,1807,1148,1898 size=700x198
2026-12-02 09:44:06 UTC  CROP  P28 P28_c01.jpg scan_box=55,663,220,800 size=700x581 on=G02
2026-12-02 09:45:40 UTC  CROP  P11 P11_c03.jpg scan_box=314,906,408,980 size=700x551
2026-12-02 09:46:36 UTC  READINGS  places=27 letters=54 seen_sha256=46c1962496a6a418658ad440befe8d55cd6cc8df4abc68d9ba6d8d487102c6bd
2026-12-02 09:49:25 UTC  APPLY  places=27 changed=12 page_sha256=f7690e6be2fff6a4be61c0e1bebd7861de0bb6ce2c040583c94d8cfdc6313078 answers_sha256=4c84e778d5118a4a3634617d4a49812236c89d743a5052f2ca30b473378fa121 unknown_commands=0
2026-12-02 09:49:26 UTC  DONE  all conditions hold
2026-12-02 10:00:33 UTC  DONE  all conditions hold
```
