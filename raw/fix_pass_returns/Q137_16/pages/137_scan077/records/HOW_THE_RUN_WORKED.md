# How the run worked: Q137_16_137_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_16_137_077

Page: cote 137, scan 77. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P08 (none (G02 x1.00)).

## The log

```
2026-12-03 12:05:28 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=24
2026-12-03 12:07:30 UTC  CROP  P01 P01_c01.jpg scan_box=386,115,718,218 size=700x217
2026-12-03 12:07:30 UTC  CROP  P02 P02_c01.jpg scan_box=738,331,1033,396 size=700x154
2026-12-03 12:07:31 UTC  CROP  P03 P03_c01.jpg scan_box=226,390,556,447 size=700x121
2026-12-03 12:07:31 UTC  CROP  P04 P04_c01.jpg scan_box=929,391,1088,452 size=700x269
2026-12-03 12:07:31 UTC  CROP  P04 P04_c02.jpg scan_box=1121,387,1338,459 size=700x232
2026-12-03 12:07:31 UTC  CROP  P05 P05_c01.jpg scan_box=404,498,529,569 size=700x398
2026-12-03 12:07:31 UTC  CROP  P06 P06_c01.jpg scan_box=633,498,892,572 size=700x200
2026-12-03 12:07:31 UTC  CROP  P09 P09_c01.jpg scan_box=803,589,1187,660 size=700x129
2026-12-03 12:07:31 UTC  CROP  P10 P10_c01.jpg scan_box=526,752,760,816 size=700x191
2026-12-03 12:07:32 UTC  CROP  P11 P11_c01.jpg scan_box=272,928,493,1068 size=700x443
2026-12-03 12:07:32 UTC  CROP  P11 P11_c02.jpg scan_box=606,925,851,1064 size=700x397
2026-12-03 12:07:32 UTC  CROP  P11 P11_c03.jpg scan_box=616,803,815,861 size=700x204
2026-12-03 12:07:32 UTC  CROP  P12 P12_c01.jpg scan_box=837,1097,1279,1179 size=700x130
2026-12-03 12:07:33 UTC  CROP  P13 P13_c01.jpg scan_box=727,1190,877,1248 size=700x271
2026-12-03 12:07:33 UTC  CROP  P14 P14_c01.jpg scan_box=480,1228,684,1304 size=700x261
2026-12-03 12:07:33 UTC  CROP  P15 P15_c01.jpg scan_box=329,1287,536,1356 size=700x233
2026-12-03 12:07:33 UTC  CROP  P16 P16_c01.jpg scan_box=350,1419,833,1491 size=700x104
2026-12-03 12:07:33 UTC  CROP  P17 P17_c01.jpg scan_box=1229,1489,1470,1560 size=700x206
2026-12-03 12:07:34 UTC  CROP  P18 P18_c01.jpg scan_box=1080,1690,1170,1757 size=700x521
2026-12-03 12:07:34 UTC  CROP  P19 P19_c01.jpg scan_box=577,1813,941,1885 size=700x138
2026-12-03 12:07:34 UTC  CROP  P20 P20_c01.jpg scan_box=262,1898,650,1959 size=700x110
2026-12-03 12:07:34 UTC  CROP  P21 P21_c01.jpg scan_box=533,1932,848,2001 size=700x153
2026-12-03 12:07:34 UTC  CROP  P24 P24_c01.jpg scan_box=280,2073,342,2149 size=571x700
2026-12-03 12:07:34 UTC  CROP  P25 P25_c01.jpg scan_box=991,746,1488,998 size=700x355 on=page.jpg
2026-12-03 12:07:35 UTC  CROP  P25 P25_c02.jpg scan_box=1021,920,1488,1128 size=700x312 on=page.jpg
2026-12-03 12:07:35 UTC  CROP  P26 P26_c01.jpg scan_box=7,916,359,1191 size=700x547 on=page.jpg
2026-12-03 12:07:35 UTC  CROP  P26 P26_c02.jpg scan_box=3,1161,344,1468 size=700x630 on=page.jpg
2026-12-03 12:09:51 UTC  READINGS  places=23 letters=40 seen_sha256=a210024d76ec44cad69f1b774f8a666c50cd8c6b93fa152272aa09b95a30d912
2026-12-03 12:11:09 UTC  CROP  P12 P12_c02.jpg scan_box=237,1181,664,1254 size=700x120
2026-12-03 12:11:09 UTC  CROP  P25 P25_c03.jpg scan_box=991,757,1495,1128 size=700x515 on=page.jpg
2026-12-03 12:11:10 UTC  CROP  P26 P26_c03.jpg scan_box=0,920,329,1442 size=441x700 on=page.jpg
2026-12-03 12:11:10 UTC  CROP  X01 X01_c01.jpg scan_box=353,655,527,731 size=700x306 on=G02
2026-12-03 12:14:00 UTC  APPLY  places=23 changed=17 page_sha256=f22bb59daba913de5a53d0231f35abfd2a01a3a05d762fd11c10ffc550784fcd answers_sha256=4ea02c472dc47ffecf3ced303b671c2b99a2bc2a0322a5a5e66f68485ee744c2 unknown_commands=0
2026-12-03 12:14:00 UTC  DONE  all conditions hold
```
