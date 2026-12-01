# How the run worked: FIXA16_43_197

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA16_43_197

Page: cote 43, scan 197. Written by tools/done.py from out/progress.log, 2026-12-01 11:33:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:53:57 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=11
2026-12-01 10:54:32 UTC  CROP  P01 P01_c01.jpg scan_box=160,63,321,150 size=700x378
2026-12-01 10:54:32 UTC  CROP  P02 P02_c01.jpg scan_box=863,159,1090,247 size=700x271
2026-12-01 10:54:32 UTC  CROP  P03 P03_c01.jpg scan_box=1376,313,1670,378 size=700x155
2026-12-01 10:54:33 UTC  CROP  P05 P05_c01.jpg scan_box=1179,537,1628,639 size=700x159
2026-12-01 10:54:33 UTC  CROP  P05 P05_c02.jpg scan_box=1199,709,1673,901 size=700x284
2026-12-01 10:54:34 UTC  CROP  P05 P05_c03.jpg scan_box=1336,910,1485,1027 size=700x550
2026-12-01 10:54:47 UTC  CROP  P06 P06_c01.jpg scan_box=256,1107,327,1198 size=546x700
2026-12-01 10:54:48 UTC  CROP  P06 P06_c02.jpg scan_box=555,1073,808,1174 size=700x279
2026-12-01 10:54:48 UTC  CROP  P07 P07_c01.jpg scan_box=175,1211,506,1342 size=700x277
2026-12-01 10:54:48 UTC  CROP  P07 P07_c02.jpg scan_box=567,1208,816,1333 size=700x351
2026-12-01 10:54:49 UTC  CROP  P08 P08_c01.jpg scan_box=221,1413,574,1487 size=700x147
2026-12-01 10:54:49 UTC  CROP  P08 P08_c02.jpg scan_box=666,1353,981,1477 size=700x276
2026-12-01 10:55:02 UTC  CROP  P09 P09_c01.jpg scan_box=1037,1293,1511,1596 size=700x447
2026-12-01 10:55:02 UTC  CROP  P10 P10_c01.jpg scan_box=258,1665,653,1763 size=700x174
2026-12-01 10:55:02 UTC  CROP  P10 P10_c02.jpg scan_box=255,1741,669,1822 size=700x137
2026-12-01 10:55:03 UTC  CROP  P10 P10_c03.jpg scan_box=286,1817,628,1894 size=700x158
2026-12-01 10:55:03 UTC  CROP  P10 P10_c04.jpg scan_box=714,1656,933,1743 size=700x278
2026-12-01 10:55:04 UTC  CROP  P10 P10_c05.jpg scan_box=749,1703,1046,1861 size=700x372
2026-12-01 10:55:20 UTC  CROP  P10 P10_c06.jpg scan_box=769,1852,1097,1982 size=700x277
2026-12-01 10:55:21 UTC  CROP  P11 P11_c01.jpg scan_box=1064,1606,1196,1687 size=700x430
2026-12-01 10:55:21 UTC  CROP  P12 P12_c01.jpg scan_box=0,1823,424,2152 size=700x543
2026-12-01 10:55:22 UTC  CROP  P04 P04_c01.jpg scan_box=1291,382,1543,444 size=700x172
2026-12-01 10:55:22 UTC  CROP  P08 P08_c03.jpg scan_box=240,1423,360,1477 size=700x315
2026-12-01 10:55:22 UTC  CROP  P05 P05_c04.jpg scan_box=1077,863,1296,975 size=700x358
2026-12-01 10:55:57 UTC  READINGS  places=12 letters=23 seen_sha256=71efb9f34ca5c9fb3fca5c576ec8a0476e40a681443ed939ca2764bcac87f5a2
2026-12-01 10:56:31 UTC  CROP  P08 P08_c04.jpg scan_box=374,1418,574,1473 size=700x192
2026-12-01 10:56:32 UTC  CROP  P10 P10_c07.jpg scan_box=801,1703,960,1798 size=700x418
2026-12-01 10:56:32 UTC  CROP  P03 P03_c02.jpg scan_box=1400,326,1489,365 size=700x307
2026-12-01 10:56:32 UTC  CROP  P04 P04_c02.jpg scan_box=1313,386,1423,431 size=700x286
2026-12-01 10:56:33 UTC  CROP  P12 P12_c02.jpg scan_box=1082,1334,1621,1567 size=700x303
2026-12-01 10:56:33 UTC  CROP  P11 P11_c02.jpg scan_box=1062,1637,1327,1787 size=700x396
2026-12-01 10:57:00 UTC  CROP  P06 P06_c03.jpg scan_box=562,1086,687,1164 size=700x437
2026-12-01 10:57:00 UTC  CROP  P07 P07_c03.jpg scan_box=175,1251,277,1320 size=700x474
2026-12-01 10:57:39 UTC  APPLY  places=12 changed=11 page_sha256=04bc67ace3ac6bec44127099892c19a534fd0ed1ff91cb1c0e28a647c276d5bc answers_sha256=9ea17774b7d64cbff7ffedf5cd0357a9985a8fc6be7031f8c15de96bab904786 unknown_commands=0
2026-12-01 10:57:57 UTC  APPLY  places=12 changed=11 page_sha256=4f03968fc1898fae564b1bb692118ededaaa8bc4ef2d1ac1dbaaf81351072673 answers_sha256=97d58115fe50142a8a9833bb4b437b461b591220560faf43c7e7cdc3c51da693 unknown_commands=0
2026-12-01 10:58:16 UTC  DONE  all conditions hold
2026-12-01 11:33:59 UTC  DONE  all conditions hold
```
