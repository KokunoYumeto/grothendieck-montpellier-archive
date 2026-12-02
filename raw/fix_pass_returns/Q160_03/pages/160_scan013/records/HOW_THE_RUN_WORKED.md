# How the run worked: Q160_03_160_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_03_160_013

Page: cote 160, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:11 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=23
2026-12-02 08:50:00 UTC  CROP  P01 P01_c01.jpg scan_box=672,73,878,157 size=700x285
2026-12-02 08:50:01 UTC  CROP  P02 P02_c01.jpg scan_box=656,139,1186,303 size=700x217
2026-12-02 08:50:01 UTC  CROP  P04 P04_c01.jpg scan_box=1093,529,1591,649 size=700x169
2026-12-02 08:50:01 UTC  CROP  P05 P05_c01.jpg scan_box=976,687,1215,784 size=700x284
2026-12-02 08:50:01 UTC  CROP  P06 P06_c01.jpg scan_box=1257,643,1602,780 size=700x278
2026-12-02 08:50:01 UTC  CROP  P07 P07_c01.jpg scan_box=559,795,715,909 size=700x512
2026-12-02 08:50:01 UTC  CROP  P08 P08_c01.jpg scan_box=966,811,1384,908 size=700x162
2026-12-02 08:50:02 UTC  CROP  P09 P09_c01.jpg scan_box=322,935,541,1012 size=700x246
2026-12-02 08:50:02 UTC  CROP  P10 P10_c01.jpg scan_box=604,928,854,1008 size=700x224
2026-12-02 08:50:02 UTC  CROP  P11 P11_c01.jpg scan_box=1476,930,1633,996 size=700x294
2026-12-02 08:50:02 UTC  CROP  P13 P13_c01.jpg scan_box=317,1131,614,1262 size=700x309
2026-12-02 08:50:02 UTC  CROP  P14 P14_c01.jpg scan_box=1400,1170,1617,1262 size=700x297
2026-12-02 08:50:02 UTC  CROP  P14 P14_c02.jpg scan_box=346,1260,783,1353 size=700x149
2026-12-02 08:50:03 UTC  CROP  P15 P15_c01.jpg scan_box=532,1350,977,1695 size=700x543
2026-12-02 08:50:03 UTC  CROP  P16 P16_c01.jpg scan_box=345,1728,513,1831 size=700x429
2026-12-02 08:50:03 UTC  CROP  P17 P17_c01.jpg scan_box=1209,1705,1574,1811 size=700x203
2026-12-02 08:50:03 UTC  CROP  P18 P18_c01.jpg scan_box=850,1849,1364,1952 size=700x140
2026-12-02 08:50:03 UTC  CROP  P21 P21_c01.jpg scan_box=996,2054,1255,2125 size=700x192
2026-12-02 08:50:03 UTC  CROP  P22 P22_c01.jpg scan_box=1057,2155,1279,2249 size=700x296
2026-12-02 08:51:46 UTC  READINGS  places=20 letters=40 seen_sha256=6605053e4b2e0562955b4cdec3de4325cb0f58197eb9d14e8ce5d394a93e5d11
2026-12-02 08:53:08 UTC  CROP  P05 P05_c02.jpg scan_box=1243,553,1584,641 size=700x181
2026-12-02 08:53:08 UTC  CROP  P17 P17_c02.jpg scan_box=1523,1703,1683,1903 size=560x700 on=page.jpg
2026-12-02 08:53:09 UTC  CROP  P24 P24_c01.jpg scan_box=717,133,895,217 size=700x330 on=G01
2026-12-02 08:53:09 UTC  CROP  P25 P25_c01.jpg scan_box=359,1138,608,1210 size=700x202 on=G03
2026-12-02 08:54:50 UTC  APPLY  places=20 changed=9 page_sha256=008c23c34f5e9bcadadc0b1788bf2054cd8ce9c7e67f2d0b964aba59c885d9d8 answers_sha256=79b9a54a88004ea4aa2015b025ed94136a72068d99456acd9fbc8cc8efea5ff1 unknown_commands=0
2026-12-02 08:54:50 UTC  DONE  all conditions hold
2026-12-02 09:17:35 UTC  DONE  all conditions hold
```
