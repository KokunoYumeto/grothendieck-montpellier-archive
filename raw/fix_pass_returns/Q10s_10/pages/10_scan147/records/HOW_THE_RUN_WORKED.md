# How the run worked: Q10s_10_10_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_10_10_147

Page: cote 10, scan 147. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 10 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 6 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:34 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=27
2026-12-02 15:50:10 UTC  CROP  P03 P03_c01.jpg scan_box=500,228,581,293 size=700x562
2026-12-02 15:50:10 UTC  CROP  P04 P04_c01.jpg scan_box=601,218,692,299 size=700x623
2026-12-02 15:50:10 UTC  CROP  P07 P07_c01.jpg scan_box=639,488,865,566 size=700x242
2026-12-02 15:50:10 UTC  CROP  P08 P08_c01.jpg scan_box=691,591,934,660 size=700x199
2026-12-02 15:50:10 UTC  CROP  P10 P10_c01.jpg scan_box=337,951,584,1044 size=700x264
2026-12-02 15:50:11 UTC  CROP  P12 P12_c01.jpg scan_box=801,1091,1201,1198 size=700x187
2026-12-02 15:50:11 UTC  CROP  P14 P14_c01.jpg scan_box=1217,1063,1560,1163 size=700x204
2026-12-02 15:50:11 UTC  CROP  P15 P15_c01.jpg scan_box=1103,1151,1566,1247 size=700x145
2026-12-02 15:50:11 UTC  CROP  P16 P16_c01.jpg scan_box=760,1239,1060,1351 size=700x261
2026-12-02 15:50:11 UTC  CROP  P18 P18_c01.jpg scan_box=1088,1333,1559,1427 size=700x140
2026-12-02 15:50:12 UTC  CROP  P19 P19_c01.jpg scan_box=529,1487,793,1576 size=700x236
2026-12-02 15:50:12 UTC  CROP  P20 P20_c01.jpg scan_box=1334,1434,1426,1513 size=700x601
2026-12-02 15:50:12 UTC  CROP  P21 P21_c01.jpg scan_box=380,1566,801,1673 size=700x178
2026-12-02 15:50:12 UTC  CROP  P22 P22_c01.jpg scan_box=989,1586,1325,1717 size=700x273
2026-12-02 15:50:12 UTC  CROP  P23 P23_c01.jpg scan_box=1337,1602,1581,1681 size=700x227
2026-12-02 15:50:12 UTC  CROP  P24 P24_c01.jpg scan_box=397,1748,636,1844 size=700x281
2026-12-02 15:50:12 UTC  CROP  P25 P25_c01.jpg scan_box=882,1764,1283,1876 size=700x196
2026-12-02 15:50:13 UTC  CROP  P27 P27_c01.jpg scan_box=627,2010,1401,2084 size=700x67
2026-12-02 15:50:13 UTC  CROP  P27 P27_c02.jpg scan_box=644,2067,1423,2115 size=700x43
2026-12-02 15:50:43 UTC  CROP  P27 P27_c03.jpg scan_box=1210,2002,1409,2113 size=700x390
2026-12-02 15:50:44 UTC  CROP  P27 P27_c04.jpg scan_box=633,2037,854,2113 size=700x241
2026-12-02 15:50:44 UTC  CROP  P12 P12_c02.jpg scan_box=791,1012,1199,1108 size=700x165
2026-12-02 15:50:44 UTC  CROP  P17 P17_c01.jpg scan_box=564,1360,789,1460 size=700x311
2026-12-02 15:50:44 UTC  CROP  P26 P26_c01.jpg scan_box=556,1907,673,1984 size=700x461
2026-12-02 15:50:44 UTC  CROP  P16 P16_c02.jpg scan_box=1049,1230,1660,1351 size=700x139
2026-12-02 15:51:18 UTC  READINGS  places=21 letters=23 seen_sha256=a1a49433627502cb4b095c2dd0bdd865c82e501b2386833cf7e3779f6a38966e
2026-12-02 15:52:23 UTC  CROP  P12 P12_c03.jpg scan_box=353,1046,436,1123 size=700x649
2026-12-02 15:52:47 UTC  CROP  X01 X01_c01.jpg scan_box=541,788,619,849 size=700x547 on=G03
2026-12-02 15:53:56 UTC  APPLY  places=21 changed=16 page_sha256=cdf1b7eff3fe0b689dbcb8b8cb64677ffb21e6a99c2cc24ca603113e85900447 answers_sha256=609b7f25d85d9a42f7c7801ee4501aa8efd15cb878df7358fab4428650ff49fe unknown_commands=0
2026-12-02 15:53:56 UTC  DONE  all conditions hold
2026-12-02 16:03:00 UTC  DONE  all conditions hold
```
