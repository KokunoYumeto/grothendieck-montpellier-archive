# How the run worked: Q161x3_05_161-3_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_05_161-3_032

Page: cote 161-3, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:31 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=13
2026-12-02 08:45:50 UTC  CROP  P01 P01_c01.jpg scan_box=714,165,1208,244 size=700x112
2026-12-02 08:45:51 UTC  CROP  P02 P02_c01.jpg scan_box=743,333,878,515 size=519x700 on=G02
2026-12-02 08:45:51 UTC  CROP  P03 P03_c01.jpg scan_box=1263,318,1598,413 size=700x199
2026-12-02 08:45:51 UTC  CROP  P04 P04_c01.jpg scan_box=572,527,978,627 size=700x172 on=G02
2026-12-02 08:45:51 UTC  CROP  P05 P05_c01.jpg scan_box=389,620,865,881 size=700x384
2026-12-02 08:45:51 UTC  CROP  P05 P05_c02.jpg scan_box=694,747,1076,1032 size=700x522
2026-12-02 08:45:52 UTC  CROP  P06 P06_c01.jpg scan_box=596,1064,817,1179 size=700x364 on=page.jpg
2026-12-02 08:45:52 UTC  CROP  P07 P07_c01.jpg scan_box=499,1211,670,1425 size=559x700
2026-12-02 08:45:52 UTC  CROP  P08 P08_c01.jpg scan_box=794,1238,1201,1412 size=700x299
2026-12-02 08:45:52 UTC  CROP  P09 P09_c01.jpg scan_box=201,1530,862,1665 size=700x143
2026-12-02 08:45:52 UTC  CROP  P09 P09_c02.jpg scan_box=923,1557,1425,1658 size=700x141
2026-12-02 08:45:53 UTC  CROP  P10 P10_c01.jpg scan_box=280,1697,795,1782 size=700x116
2026-12-02 08:45:53 UTC  CROP  P11 P11_c01.jpg scan_box=516,1832,751,2212 size=433x700 on=page.jpg
2026-12-02 08:45:53 UTC  CROP  P12 P12_c01.jpg scan_box=1085,1777,1198,1846 size=700x427
2026-12-02 08:45:53 UTC  CROP  P13 P13_c01.jpg scan_box=1078,1840,1193,1946 size=700x645
2026-12-02 08:45:53 UTC  CROP  P14 P14_c01.jpg scan_box=1240,1780,1314,1945 size=314x700
2026-12-02 08:45:53 UTC  CROP  P15 P15_c01.jpg scan_box=1069,1841,1183,1956 size=694x700
2026-12-02 08:45:54 UTC  CROP  P16 P16_c01.jpg scan_box=1069,1920,1164,2038 size=564x700
2026-12-02 08:45:54 UTC  CROP  P17 P17_c01.jpg scan_box=1216,1987,1296,2065 size=700x682
2026-12-02 08:46:54 UTC  CROP  P04 P04_c02.jpg scan_box=621,551,739,618 size=700x397 on=G02
2026-12-02 08:46:54 UTC  CROP  P05 P05_c03.jpg scan_box=399,672,516,752 size=700x479
2026-12-02 08:46:55 UTC  CROP  P08 P08_c02.jpg scan_box=943,1233,1104,1315 size=700x357
2026-12-02 08:46:55 UTC  CROP  P09 P09_c03.jpg scan_box=549,1527,667,1655 size=645x700
2026-12-02 08:46:55 UTC  CROP  P10 P10_c02.jpg scan_box=347,1712,418,1780 size=700x670
2026-12-02 08:46:55 UTC  CROP  P11 P11_c02.jpg scan_box=525,1845,636,1974 size=602x700 on=page.jpg
2026-12-02 08:47:56 UTC  READINGS  places=17 letters=34 seen_sha256=0f05bab42a1be821c3abcf40d151e1f17c8d61e005e61dcd2904b99f39576e2e
2026-12-02 08:49:43 UTC  CROP  P04 P04_c03.jpg scan_box=750,548,866,617 size=700x416 on=G02
2026-12-02 08:49:43 UTC  CROP  P09 P09_c04.jpg scan_box=273,1566,559,1670 size=700x255
2026-12-02 08:51:09 UTC  APPLY  places=17 changed=7 page_sha256=4a9322bffb0e37777199f6ebc4e16039f8b627ba49bee457a62360d2f2bb4c64 answers_sha256=92bce4a92c71d92d60a5b343778772a0c3f293f082bae13217b11ebc2a88a33b unknown_commands=0
2026-12-02 08:51:09 UTC  DONE  all conditions hold
2026-12-02 09:01:07 UTC  APPLY  places=17 changed=7 page_sha256=4a9322bffb0e37777199f6ebc4e16039f8b627ba49bee457a62360d2f2bb4c64 answers_sha256=c28831b061693ed78e856f52a449207bd3ca53c0801ef3e092491ff77ab202af unknown_commands=0
2026-12-02 09:01:07 UTC  DONE  all conditions hold
2026-12-02 09:02:08 UTC  DONE  all conditions hold
```
