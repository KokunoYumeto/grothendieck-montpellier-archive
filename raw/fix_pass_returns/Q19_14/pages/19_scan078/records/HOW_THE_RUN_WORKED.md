# How the run worked: Q19_14_19_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_14_19_078

Page: cote 19, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 6 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 14 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:51:16 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=33
2026-12-02 08:53:46 UTC  CROP  P01 P01_c01.jpg scan_box=205,104,412,164 size=700x203
2026-12-02 08:53:46 UTC  CROP  P02 P02_c01.jpg scan_box=1155,101,1359,184 size=700x285
2026-12-02 08:53:46 UTC  CROP  P03 P03_c01.jpg scan_box=30,300,350,461 size=700x352
2026-12-02 08:53:46 UTC  CROP  P06 P06_c01.jpg scan_box=1119,303,1269,370 size=700x313
2026-12-02 08:53:46 UTC  CROP  P08 P08_c01.jpg scan_box=321,380,382,449 size=619x700
2026-12-02 08:53:46 UTC  CROP  P10 P10_c01.jpg scan_box=257,473,325,522 size=700x504
2026-12-02 08:53:47 UTC  CROP  P11 P11_c01.jpg scan_box=826,450,1067,525 size=700x218
2026-12-02 08:53:47 UTC  CROP  P13 P13_c01.jpg scan_box=710,603,907,750 size=700x522
2026-12-02 08:53:47 UTC  CROP  P14 P14_c01.jpg scan_box=685,741,842,812 size=700x317
2026-12-02 08:53:47 UTC  CROP  P15 P15_c01.jpg scan_box=1477,676,1631,763 size=700x395
2026-12-02 08:53:47 UTC  CROP  P16 P16_c01.jpg scan_box=575,823,646,891 size=700x670
2026-12-02 08:53:47 UTC  CROP  P17 P17_c01.jpg scan_box=923,792,1179,986 size=700x530
2026-12-02 08:53:48 UTC  CROP  P22 P22_c01.jpg scan_box=924,1442,1024,1521 size=700x553
2026-12-02 08:53:48 UTC  CROP  P24 P24_c01.jpg scan_box=566,1568,882,1637 size=700x153
2026-12-02 08:53:48 UTC  CROP  P27 P27_c01.jpg scan_box=895,1740,953,1835 size=427x700
2026-12-02 08:53:48 UTC  CROP  P29 P29_c01.jpg scan_box=484,1826,1110,1926 size=700x112 on=G03
2026-12-02 08:53:48 UTC  CROP  P30 P30_c01.jpg scan_box=447,1898,881,1998 size=700x161
2026-12-02 08:53:48 UTC  CROP  P32 P32_c01.jpg scan_box=765,1974,972,2038 size=700x216
2026-12-02 08:53:48 UTC  CROP  P33 P33_c01.jpg scan_box=1087,1924,1486,2042 size=700x207
2026-12-02 08:53:49 UTC  CROP  P35 P35_c01.jpg scan_box=28,311,236,469 size=700x532 on=G01
2026-12-02 08:53:49 UTC  CROP  P36 P36_c01.jpg scan_box=66,458,208,556 size=700x483 on=G01
2026-12-02 08:53:49 UTC  CROP  P37 P37_c01.jpg scan_box=20,599,359,740 size=700x291 on=G02
2026-12-02 08:53:49 UTC  CROP  P38 P38_c01.jpg scan_box=57,1264,224,1418 size=700x646 on=G02
2026-12-02 08:53:49 UTC  CROP  P39 P39_c01.jpg scan_box=21,1723,513,1846 size=700x175
2026-12-02 08:53:49 UTC  CROP  P41 P41_c01.jpg scan_box=814,2020,1241,2123 size=700x169 on=G04
2026-12-02 08:53:49 UTC  CROP  P41 P41_c02.jpg scan_box=1214,2020,1574,2128 size=700x210 on=G04
2026-12-02 08:53:50 UTC  CROP  X01 X01_c01.jpg scan_box=593,733,675,788 size=700x470 on=G02
2026-12-02 08:56:47 UTC  READINGS  places=31 letters=58 seen_sha256=3abf5a502bb481dce5bba503b6d84d76de1ff9551aa371a041a61278a4d8143d
2026-12-02 09:00:54 UTC  APPLY  places=31 changed=12 page_sha256=240f659e066079123e546779ea34869de2324944835f0d3a2de55c0f231b6116 answers_sha256=c263c91e06ccab19522b2890e2afbdbf53a380c620ee933b23d6c0871fa2eaa0 unknown_commands=0
2026-12-02 09:00:54 UTC  DONE  all conditions hold
2026-12-02 09:30:33 UTC  APPLY  places=31 changed=12 page_sha256=240f659e066079123e546779ea34869de2324944835f0d3a2de55c0f231b6116 answers_sha256=e5d239b29c5dbcfc7856ceb61f34752aadd08391a12c8d616b0dcd304cc3ab16 unknown_commands=0
2026-12-02 09:30:33 UTC  DONE  all conditions hold
2026-12-02 09:33:10 UTC  DONE  all conditions hold
```
