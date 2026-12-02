# How the run worked: Q121_01_121_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_01_121_008

Page: cote 121, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:46 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=34
2026-12-02 09:10:26 UTC  CROP  P02 P02_c01.jpg scan_box=239,161,1012,334 size=700x157
2026-12-02 09:10:26 UTC  CROP  P02 P02_c02.jpg scan_box=959,159,1454,236 size=700x109
2026-12-02 09:10:26 UTC  CROP  P03 P03_c01.jpg scan_box=1249,191,1634,286 size=700x173
2026-12-02 09:10:26 UTC  CROP  P03 P03_c02.jpg scan_box=231,320,552,414 size=700x205
2026-12-02 09:10:27 UTC  CROP  P06 P06_c01.jpg scan_box=1243,406,1577,499 size=700x195
2026-12-02 09:10:27 UTC  CROP  P07 P07_c01.jpg scan_box=433,509,555,589 size=700x459 on=G02
2026-12-02 09:10:27 UTC  CROP  P08 P08_c01.jpg scan_box=257,620,434,698 size=700x308
2026-12-02 09:10:27 UTC  CROP  P09 P09_c01.jpg scan_box=541,702,665,791 size=700x502
2026-12-02 09:10:27 UTC  CROP  P11 P11_c01.jpg scan_box=1526,673,1637,733 size=700x378
2026-12-02 09:10:27 UTC  CROP  P12 P12_c01.jpg scan_box=510,786,870,880 size=700x183
2026-12-02 09:10:28 UTC  CROP  P13 P13_c01.jpg scan_box=1090,1058,1394,1143 size=700x196
2026-12-02 09:10:28 UTC  CROP  P14 P14_c01.jpg scan_box=310,1165,421,1255 size=700x568
2026-12-02 09:10:28 UTC  CROP  P16 P16_c01.jpg scan_box=684,1263,772,1344 size=700x644
2026-12-02 09:10:28 UTC  CROP  P18 P18_c01.jpg scan_box=1369,1262,1611,1334 size=700x208
2026-12-02 09:10:28 UTC  CROP  P20 P20_c01.jpg scan_box=288,1359,545,1455 size=700x261
2026-12-02 09:10:28 UTC  CROP  P22 P22_c01.jpg scan_box=1037,1353,1349,1437 size=700x188
2026-12-02 09:10:29 UTC  CROP  P27 P27_c01.jpg scan_box=1171,1683,1454,1757 size=700x183
2026-12-02 09:10:29 UTC  CROP  P30 P30_c01.jpg scan_box=1109,1958,1312,2050 size=700x317
2026-12-02 09:10:29 UTC  CROP  P31 P31_c01.jpg scan_box=981,2046,1082,2134 size=700x610
2026-12-02 09:10:29 UTC  CROP  P32 P32_c01.jpg scan_box=1487,2053,1553,2116 size=700x668
2026-12-02 09:10:29 UTC  CROP  X01 X01_c01.jpg scan_box=1026,308,1173,414 size=700x505 on=G01
2026-12-02 09:11:14 UTC  READINGS  places=18 letters=35 seen_sha256=0c514ca97ab8d068da59d84e01f4993a6de5695a5ce1ab104378c31726206de7
2026-12-02 09:12:08 UTC  CROP  X02 X02_c01.jpg scan_box=1429,300,1635,390 size=700x306 on=G01
2026-12-02 09:13:02 UTC  APPLY  places=18 changed=8 page_sha256=61e5d7b4a1d4f1a6f5556e7003595bcc6a6f808ee795b53fe95ccb60ff8143e0 answers_sha256=fa15250abfd1ade7495d0676dfe0c9cf990ae48a6e8ff4f44078d0eb98ede98a unknown_commands=0
2026-12-02 09:13:02 UTC  DONE  all conditions hold
2026-12-02 09:25:41 UTC  APPLY  places=18 changed=8 page_sha256=61e5d7b4a1d4f1a6f5556e7003595bcc6a6f808ee795b53fe95ccb60ff8143e0 answers_sha256=c712667865096c90657bb68df81aac6b5894686391774ce687b5174beface94d unknown_commands=0
2026-12-02 09:25:41 UTC  DONE  all conditions hold
2026-12-02 09:32:13 UTC  DONE  all conditions hold
```
