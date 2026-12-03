# How the run worked: Q46_14_46_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_14_46_036

Page: cote 46, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 20:48:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:38:46 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=25
2026-12-03 20:39:11 UTC  CROP  P01 P01_c01.jpg scan_box=64,22,606,181 size=700x205
2026-12-03 20:39:11 UTC  CROP  P01 P01_c02.jpg scan_box=241,187,478,284 size=700x286
2026-12-03 20:39:11 UTC  CROP  P02 P02_c01.jpg scan_box=192,329,581,410 size=700x146 on=G02
2026-12-03 20:39:11 UTC  CROP  P02 P02_c02.jpg scan_box=191,407,494,580 size=700x400 on=G02
2026-12-03 20:39:11 UTC  CROP  P03 P03_c01.jpg scan_box=1447,257,1527,342 size=659x700
2026-12-03 20:39:11 UTC  CROP  P04 P04_c01.jpg scan_box=1347,333,1462,394 size=700x371
2026-12-03 20:39:12 UTC  CROP  P05 P05_c01.jpg scan_box=915,400,997,491 size=631x700
2026-12-03 20:39:12 UTC  CROP  P06 P06_c01.jpg scan_box=1122,538,1361,615 size=700x226
2026-12-03 20:39:12 UTC  CROP  P07 P07_c01.jpg scan_box=548,685,675,780 size=700x524
2026-12-03 20:39:12 UTC  CROP  P09 P09_c01.jpg scan_box=1195,658,1332,755 size=700x496
2026-12-03 20:39:12 UTC  CROP  P12 P12_c01.jpg scan_box=575,774,912,870 size=700x199
2026-12-03 20:39:12 UTC  CROP  P13 P13_c01.jpg scan_box=479,1052,799,1160 size=700x236
2026-12-03 20:39:12 UTC  CROP  P13 P13_c02.jpg scan_box=796,1011,1049,1176 size=700x457
2026-12-03 20:39:12 UTC  CROP  P14 P14_c01.jpg scan_box=810,1253,1027,1327 size=700x239
2026-12-03 20:39:12 UTC  CROP  P15 P15_c01.jpg scan_box=1140,1201,1641,1315 size=700x159
2026-12-03 20:39:12 UTC  CROP  P16 P16_c01.jpg scan_box=785,1336,915,1437 size=700x544
2026-12-03 20:39:12 UTC  CROP  P17 P17_c01.jpg scan_box=1215,1440,1377,1504 size=700x277
2026-12-03 20:39:12 UTC  CROP  P18 P18_c01.jpg scan_box=281,1610,438,1686 size=700x339
2026-12-03 20:39:13 UTC  CROP  P19 P19_c01.jpg scan_box=1306,1533,1392,1607 size=700x602
2026-12-03 20:39:13 UTC  CROP  P20 P20_c01.jpg scan_box=582,1633,1453,1759 size=700x101
2026-12-03 20:39:13 UTC  CROP  P20 P20_c02.jpg scan_box=279,1768,898,1895 size=700x144
2026-12-03 20:39:13 UTC  CROP  P21 P21_c01.jpg scan_box=532,1875,712,1945 size=700x272
2026-12-03 20:39:13 UTC  CROP  P25 P25_c01.jpg scan_box=455,1948,785,2036 size=700x187
2026-12-03 20:39:13 UTC  CROP  P26 P26_c01.jpg scan_box=745,57,864,168 size=700x653
2026-12-03 20:39:13 UTC  CROP  P28 P28_c01.jpg scan_box=34,19,558,195 size=700x235
2026-12-03 20:41:00 UTC  READINGS  places=21 letters=40 seen_sha256=5f6d60ae76f1d5489da628edcf29f9bbb722e0ae854ba02653045762db347a74
2026-12-03 20:41:47 UTC  APPLY  places=21 changed=6 page_sha256=1b36b32f19ca9822b0cb742fc01e6073cbfe3823a4b60a19b9d25c5c0d9f073b answers_sha256=c490c94b0381fc90af05421c1c8201b81ffc5072993a12455a956f50d18c0ac1 unknown_commands=0
2026-12-03 20:41:47 UTC  DONE  all conditions hold
2026-12-03 20:48:09 UTC  DONE  all conditions hold
```
