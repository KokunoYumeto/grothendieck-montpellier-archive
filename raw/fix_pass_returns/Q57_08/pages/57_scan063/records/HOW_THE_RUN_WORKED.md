# How the run worked: Q57_08_57_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_08_57_063

Page: cote 57, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 09:07:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:03:42 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=20
2026-12-03 09:04:48 UTC  CROP  P01 P01_c01.jpg scan_box=1011,95,1401,191 size=700x172 on=page.jpg
2026-12-03 09:04:49 UTC  CROP  P02 P02_c01.jpg scan_box=1404,87,1675,191 size=700x269 on=page.jpg
2026-12-03 09:04:49 UTC  CROP  P04 P04_c01.jpg scan_box=310,479,570,557 size=700x210
2026-12-03 09:04:49 UTC  CROP  P06 P06_c01.jpg scan_box=528,650,613,715 size=700x535
2026-12-03 09:04:49 UTC  CROP  P08 P08_c01.jpg scan_box=1459,611,1666,683 size=700x243
2026-12-03 09:04:49 UTC  CROP  P09 P09_c01.jpg scan_box=1053,799,1270,870 size=700x229
2026-12-03 09:04:49 UTC  CROP  P13 P13_c01.jpg scan_box=953,1171,1171,1251 size=700x257
2026-12-03 09:04:49 UTC  CROP  P14 P14_c01.jpg scan_box=326,1318,433,1387 size=700x451
2026-12-03 09:04:50 UTC  CROP  P15 P15_c01.jpg scan_box=605,1292,857,1355 size=700x175
2026-12-03 09:04:50 UTC  CROP  P16 P16_c01.jpg scan_box=421,1393,588,1465 size=700x302 on=G04
2026-12-03 09:04:50 UTC  CROP  P18 P18_c01.jpg scan_box=322,1468,610,1568 size=700x243
2026-12-03 09:04:50 UTC  CROP  P19 P19_c01.jpg scan_box=1201,1460,1336,1546 size=700x446
2026-12-03 09:04:50 UTC  CROP  P20 P20_c01.jpg scan_box=538,1788,637,1874 size=700x608
2026-12-03 09:04:50 UTC  CROP  P20 P20_c02.jpg scan_box=324,1920,673,2093 size=700x347
2026-12-03 09:04:50 UTC  CROP  P20 P20_c03.jpg scan_box=673,1911,858,2002 size=700x344
2026-12-03 09:04:51 UTC  CROP  X01 X01_c01.jpg scan_box=618,95,717,175 size=700x566 on=page.jpg
2026-12-03 09:04:51 UTC  CROP  X02 X02_c01.jpg scan_box=823,188,1030,261 size=700x247 on=G01
2026-12-03 09:06:03 UTC  READINGS  places=15 letters=30 seen_sha256=04a7e882994187fd6798cfe1ef62cefea3b3f963931716f0cb44fab022a8cbb1
2026-12-03 09:06:47 UTC  CROP  X02 X02_c02.jpg scan_box=940,717,1018,775 size=700x521 on=G02
2026-12-03 09:07:51 UTC  APPLY  places=15 changed=5 page_sha256=ada0e0f9949475735bcaf395f1162e5a5a4e3e50e429ec20e208bb98b4400f47 answers_sha256=bf16e03de6692b59ae33a32a602726d15f96aab4c22a935a4b6f0ccf0b0461fa unknown_commands=0
2026-12-03 09:07:51 UTC  DONE  all conditions hold
```
