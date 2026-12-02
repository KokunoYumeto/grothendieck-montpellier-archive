# How the run worked: Q158_02_158_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_02_158_012

Page: cote 158, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:05:51 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=25
2026-12-02 12:07:35 UTC  CROP  P01 P01_c01.jpg scan_box=1201,128,1495,219 size=700x217 on=G01
2026-12-02 12:07:35 UTC  CROP  P03 P03_c01.jpg scan_box=862,217,1164,351 size=700x311 on=G01
2026-12-02 12:07:35 UTC  CROP  P03 P03_c02.jpg scan_box=1180,226,1658,385 size=700x233 on=G01
2026-12-02 12:07:35 UTC  CROP  P04 P04_c01.jpg scan_box=282,354,537,497 size=700x393 on=G01
2026-12-02 12:07:35 UTC  CROP  P07 P07_c01.jpg scan_box=351,617,657,732 size=700x263 on=G01
2026-12-02 12:07:35 UTC  CROP  P08 P08_c01.jpg scan_box=1119,579,1309,706 size=700x468 on=G01
2026-12-02 12:07:36 UTC  CROP  P09 P09_c01.jpg scan_box=788,705,999,805 size=700x332 on=G02
2026-12-02 12:07:36 UTC  CROP  P10 P10_c01.jpg scan_box=629,910,1009,1029 size=700x219 on=G02
2026-12-02 12:07:36 UTC  CROP  P11 P11_c01.jpg scan_box=825,1005,1074,1127 size=700x343 on=G02
2026-12-02 12:07:36 UTC  CROP  P12 P12_c01.jpg scan_box=167,1090,609,1394 size=700x481 on=G03
2026-12-02 12:07:36 UTC  CROP  X01 X01_c01.jpg scan_box=997,1133,1158,1256 size=700x535 on=G03
2026-12-02 12:07:36 UTC  CROP  P14 P14_c01.jpg scan_box=409,1426,759,1586 size=700x320 on=G03
2026-12-02 12:07:36 UTC  CROP  P16 P16_c01.jpg scan_box=1020,1500,1337,1673 size=700x382 on=G04
2026-12-02 12:07:37 UTC  CROP  P17 P17_c01.jpg scan_box=1307,1556,1500,1780 size=603x700 on=G04
2026-12-02 12:07:37 UTC  CROP  P17 P17_c02.jpg scan_box=1473,1552,1652,1780 size=550x700 on=G04
2026-12-02 12:07:37 UTC  CROP  P22 P22_c01.jpg scan_box=232,2157,930,2267 size=700x110 on=G05
2026-12-02 12:07:37 UTC  CROP  P22 P22_c02.jpg scan_box=1282,2070,1415,2230 size=582x700 on=G05
2026-12-02 12:07:37 UTC  CROP  P24 P24_c01.jpg scan_box=1346,2224,1570,2315 size=700x284 on=G05
2026-12-02 12:07:37 UTC  CROP  P25 P25_c01.jpg scan_box=1572,2229,1659,2297 size=700x547 on=G05
2026-12-02 12:09:29 UTC  CROP  P10 P10_c02.jpg scan_box=890,928,963,1021 size=549x700 on=G02
2026-12-02 12:09:29 UTC  READINGS  places=15 letters=30 seen_sha256=e3720c6c2ee2aee605cf4f1ebd128c69e58259628d3522e86171b1d19ebb4520
2026-12-02 12:10:39 UTC  CROP  P14 P14_c02.jpg scan_box=1369,1347,1522,1454 size=700x490 on=G04
2026-12-02 12:10:40 UTC  CROP  P14 P14_c03.jpg scan_box=684,1606,819,1697 size=700x472 on=G04
2026-12-02 12:13:00 UTC  APPLY  places=15 changed=4 page_sha256=1b2bde436b84b5d27412cf7b35e88b4491e0ef658b1283242d45c3e90ae8eb84 answers_sha256=9f92be40a8441138cb17524761fc3924f9adaf8272afd0779e05e86b003062dd unknown_commands=0
2026-12-02 12:13:00 UTC  DONE  all conditions hold
2026-12-02 12:15:34 UTC  DONE  all conditions hold
```
