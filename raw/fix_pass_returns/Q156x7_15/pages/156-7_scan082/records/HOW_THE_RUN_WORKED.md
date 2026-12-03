# How the run worked: Q156x7_15_156-7_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_15_156-7_082

Page: cote 156-7, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 12:09:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 13 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:01:13 UTC  PLACES  places=27 pictures=5 his=1 placed_by_map=24
2026-12-03 12:02:16 UTC  CROP  P01 P01_c01.jpg scan_box=1471,108,1642,168 size=700x246
2026-12-03 12:02:16 UTC  CROP  P02 P02_c01.jpg scan_box=1348,276,1627,359 size=700x208
2026-12-03 12:02:17 UTC  CROP  P03 P03_c01.jpg scan_box=410,366,598,446 size=700x298
2026-12-03 12:02:17 UTC  CROP  P04 P04_c01.jpg scan_box=1248,360,1563,437 size=700x171
2026-12-03 12:02:17 UTC  CROP  P05 P05_c01.jpg scan_box=287,598,381,650 size=700x387
2026-12-03 12:02:17 UTC  CROP  P06 P06_c01.jpg scan_box=816,553,914,630 size=700x550
2026-12-03 12:02:17 UTC  CROP  P07 P07_c01.jpg scan_box=936,494,1204,611 size=700x306
2026-12-03 12:02:17 UTC  CROP  P08 P08_c01.jpg scan_box=1265,645,1567,776 size=700x304
2026-12-03 12:02:18 UTC  CROP  P09 P09_c01.jpg scan_box=1317,691,1590,802 size=700x285
2026-12-03 12:02:18 UTC  CROP  P10 P10_c01.jpg scan_box=545,824,896,933 size=700x217
2026-12-03 12:02:18 UTC  CROP  P11 P11_c01.jpg scan_box=1207,805,1378,882 size=700x315
2026-12-03 12:02:18 UTC  CROP  P12 P12_c01.jpg scan_box=225,1125,589,1246 size=700x233
2026-12-03 12:02:18 UTC  CROP  P13 P13_c01.jpg scan_box=1297,1058,1618,1163 size=700x229
2026-12-03 12:02:18 UTC  CROP  P14 P14_c01.jpg scan_box=444,1210,572,1295 size=700x465
2026-12-03 12:02:19 UTC  CROP  P16 P16_c01.jpg scan_box=1450,1157,1622,1246 size=700x362
2026-12-03 12:02:19 UTC  CROP  P17 P17_c01.jpg scan_box=998,1363,1155,1484 size=700x539
2026-12-03 12:02:19 UTC  CROP  P18 P18_c01.jpg scan_box=1311,1473,1656,1571 size=700x199
2026-12-03 12:02:19 UTC  CROP  P19 P19_c01.jpg scan_box=1244,1643,1506,1754 size=700x297
2026-12-03 12:03:49 UTC  CROP  P20 P20_c01.jpg scan_box=601,2057,1029,2158 size=700x165
2026-12-03 12:03:49 UTC  CROP  P21 P21_c01.jpg scan_box=994,2000,1290,2138 size=700x326
2026-12-03 12:03:50 UTC  CROP  P22 P22_c01.jpg scan_box=302,2256,444,2317 size=700x301
2026-12-03 12:03:50 UTC  CROP  P23 P23_c01.jpg scan_box=952,2213,1210,2272 size=700x160
2026-12-03 12:03:50 UTC  CROP  P24 P24_c01.jpg scan_box=563,2272,700,2341 size=700x353
2026-12-03 12:03:50 UTC  CROP  P25 P25_c01.jpg scan_box=761,187,1306,264 size=700x99 on=G01
2026-12-03 12:03:50 UTC  CROP  P25 P25_c02.jpg scan_box=1281,166,1644,258 size=700x177 on=G01
2026-12-03 12:03:50 UTC  CROP  P26 P26_c01.jpg scan_box=59,745,140,869 size=457x700 on=page.jpg
2026-12-03 12:03:50 UTC  CROP  P27 P27_c01.jpg scan_box=29,1889,350,2307 size=538x700 on=G05
2026-12-03 12:05:26 UTC  READINGS  places=27 letters=51 seen_sha256=d5143d0b4d44dc72dab9a2c3875ea83a28d2730d1d9607008bd9c3cbab8e7131
2026-12-03 12:07:51 UTC  CROP  P25 P25_c03.jpg scan_box=1495,174,1588,220 size=700x346 on=G01
2026-12-03 12:07:51 UTC  CROP  P25 P25_c04.jpg scan_box=759,204,874,255 size=700x310 on=G01
2026-12-03 12:07:51 UTC  CROP  P27 P27_c02.jpg scan_box=231,1887,352,2010 size=689x700 on=G05
2026-12-03 12:09:29 UTC  APPLY  places=27 changed=17 page_sha256=7fd22e0a44e4c4a705428004bc84c45b4a02a173225833e3e4c18201cc59ef7a answers_sha256=d291f13f1aa85308e28a82b7b222c0b123e8c516b6c147a5e28ff2ade8468b7f unknown_commands=0
2026-12-03 12:09:29 UTC  DONE  all conditions hold
```
