# How the run worked: P79_24_79_240

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_24_79_240

Page: cote 79, scan 240. Written by tools/done.py from out/progress.log, 2026-12-02 08:23:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 15 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:02 UTC  PLACES  places=25 pictures=3 his=0 placed_by_map=31
2026-12-02 07:58:58 UTC  CROP  P01 P01_c01.jpg scan_box=336,54,412,110 size=700x516
2026-12-02 07:58:58 UTC  CROP  P02 P02_c01.jpg scan_box=548,74,981,163 size=700x144
2026-12-02 07:58:58 UTC  CROP  P02 P02_c02.jpg scan_box=1125,72,1540,163 size=700x153
2026-12-02 07:58:58 UTC  CROP  P05 P05_c01.jpg scan_box=344,219,430,306 size=692x700
2026-12-02 07:58:58 UTC  CROP  P07 P07_c01.jpg scan_box=883,173,977,251 size=700x581
2026-12-02 07:58:58 UTC  CROP  P09 P09_c01.jpg scan_box=982,249,1193,358 size=700x362
2026-12-02 07:58:58 UTC  CROP  P11 P11_c01.jpg scan_box=868,334,1071,414 size=700x276
2026-12-02 07:58:59 UTC  CROP  P12 P12_c01.jpg scan_box=350,454,492,525 size=700x350
2026-12-02 07:58:59 UTC  CROP  P13 P13_c01.jpg scan_box=522,429,798,508 size=700x200
2026-12-02 07:58:59 UTC  CROP  P14 P14_c01.jpg scan_box=1290,380,1456,446 size=700x278
2026-12-02 07:58:59 UTC  CROP  P15 P15_c01.jpg scan_box=1398,521,1645,616 size=700x269
2026-12-02 07:58:59 UTC  CROP  P16 P16_c01.jpg scan_box=699,654,788,736 size=700x645
2026-12-02 08:00:13 UTC  CROP  P17 P17_c01.jpg scan_box=1024,605,1421,701 size=700x169
2026-12-02 08:00:14 UTC  CROP  P19 P19_c01.jpg scan_box=1106,858,1626,969 size=700x149
2026-12-02 08:00:14 UTC  CROP  P20 P20_c01.jpg scan_box=673,1073,1081,1182 size=700x187
2026-12-02 08:00:14 UTC  CROP  P22 P22_c01.jpg scan_box=319,1267,514,1372 size=700x377
2026-12-02 08:00:14 UTC  CROP  P24 P24_c01.jpg scan_box=723,1298,1151,1411 size=700x185
2026-12-02 08:00:14 UTC  CROP  P24 P24_c02.jpg scan_box=547,1398,1213,1541 size=700x150
2026-12-02 08:00:14 UTC  CROP  P24 P24_c03.jpg scan_box=1039,1352,1634,1536 size=700x216
2026-12-02 08:00:14 UTC  CROP  P24 P24_c04.jpg scan_box=985,1554,1558,1715 size=700x197
2026-12-02 08:00:15 UTC  CROP  P25 P25_c01.jpg scan_box=1304,1673,1556,1801 size=700x356 on=G03
2026-12-02 08:00:15 UTC  CROP  P26 P26_c01.jpg scan_box=259,1854,579,1970 size=700x254
2026-12-02 08:00:15 UTC  CROP  P26 P26_c02.jpg scan_box=638,1845,1117,1956 size=700x162
2026-12-02 08:00:15 UTC  CROP  P27 P27_c01.jpg scan_box=1112,1800,1489,1928 size=700x238
2026-12-02 08:00:15 UTC  CROP  P29 P29_c01.jpg scan_box=304,2140,426,2216 size=700x436
2026-12-02 08:00:15 UTC  CROP  P31 P31_c01.jpg scan_box=865,2049,1485,2155 size=700x120
2026-12-02 08:00:53 UTC  CROP  P24 P24_c05.jpg scan_box=1128,1524,1266,1626 size=700x517 on=G03
2026-12-02 08:01:59 UTC  READINGS  places=25 letters=50 seen_sha256=4015a3fa12199cb3a901212929d54a8ac3147cb022a470fc1afe63183589afd3
2026-12-02 08:02:25 UTC  CROP  P02 P02_c03.jpg scan_box=1081,65,1217,150 size=700x438
2026-12-02 08:05:00 UTC  APPLY  places=25 changed=5 page_sha256=1a62962d93a6856eb0cf1a8c45f91f23a464837f4a7d73416f635f7eb08cd0b1 answers_sha256=ed370cb70a9e419b2e28799c6e624e625d58789424f683172d656a173a0f3631 unknown_commands=0
2026-12-02 08:05:00 UTC  DONE  all conditions hold
2026-12-02 08:23:54 UTC  DONE  all conditions hold
```
