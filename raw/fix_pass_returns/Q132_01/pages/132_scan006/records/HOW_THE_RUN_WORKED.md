# How the run worked: Q132_01_132_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_01_132_006

Page: cote 132, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:09 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=19
2026-12-02 11:52:33 UTC  CROP  P01 P01_c01.jpg scan_box=62,83,542,262 size=700x261
2026-12-02 11:52:33 UTC  CROP  P02 P02_c01.jpg scan_box=121,334,469,494 size=700x322
2026-12-02 11:52:33 UTC  CROP  P03 P03_c01.jpg scan_box=969,335,1454,510 size=700x253
2026-12-02 11:52:33 UTC  CROP  P04 P04_c01.jpg scan_box=128,580,516,812 size=700x419
2026-12-02 11:52:33 UTC  CROP  P05 P05_c01.jpg scan_box=1157,563,1469,697 size=700x301
2026-12-02 11:52:34 UTC  CROP  P06 P06_c01.jpg scan_box=904,679,1261,935 size=700x502
2026-12-02 11:52:34 UTC  CROP  P07 P07_c01.jpg scan_box=178,997,561,1076 size=700x144 on=G03
2026-12-02 11:52:34 UTC  CROP  P08 P08_c01.jpg scan_box=560,930,1011,1056 size=700x196
2026-12-02 11:52:34 UTC  CROP  P09 P09_c01.jpg scan_box=543,1056,641,1111 size=700x393
2026-12-02 11:52:34 UTC  CROP  P12 P12_c01.jpg scan_box=901,1273,1027,1360 size=700x483
2026-12-02 11:52:35 UTC  CROP  P12 P12_c02.jpg scan_box=991,1187,1178,1254 size=700x251 on=G03
2026-12-02 11:52:35 UTC  CROP  P14 P14_c01.jpg scan_box=509,1467,592,1564 size=599x700
2026-12-02 11:52:35 UTC  CROP  P16 P16_c01.jpg scan_box=1448,1455,1642,1536 size=700x292
2026-12-02 11:52:35 UTC  CROP  P17 P17_c01.jpg scan_box=722,1576,870,1675 size=700x468
2026-12-02 11:52:35 UTC  CROP  P18 P18_c01.jpg scan_box=357,1680,683,1845 size=700x354
2026-12-02 11:52:35 UTC  CROP  P18 P18_c02.jpg scan_box=863,1814,1388,1907 size=700x124
2026-12-02 11:52:36 UTC  CROP  P18 P18_c03.jpg scan_box=955,1885,1475,1971 size=700x116
2026-12-02 11:52:36 UTC  CROP  P19 P19_c01.jpg scan_box=873,2092,1343,2193 size=700x150
2026-12-02 11:52:36 UTC  CROP  P19 P19_c02.jpg scan_box=898,2179,1192,2270 size=700x217
2026-12-02 11:52:36 UTC  CROP  P19 P19_c03.jpg scan_box=1350,2245,1537,2327 size=700x307
2026-12-02 11:52:36 UTC  CROP  P20 P20_c01.jpg scan_box=532,2088,841,2233 size=700x328 on=G06
2026-12-02 11:54:23 UTC  READINGS  places=16 letters=32 seen_sha256=c9135be9a7d0be1aca1de468d8f6d2d5362a9685fd839bac33cd87eade7ed0ee
2026-12-02 11:56:27 UTC  CROP  P18 P18_c04.jpg scan_box=571,1743,675,1822 size=700x532
2026-12-02 11:58:48 UTC  APPLY  places=16 changed=7 page_sha256=b8f0f5b9968578e945c03612de65b969e05bff9bde22bb40bb7f49f41c816fc4 answers_sha256=34dea57f4c64ddec27c2f1a26e09478cad6f7e3df33b23275456cc5195c478e4 unknown_commands=0
2026-12-02 11:58:48 UTC  DONE  all conditions hold
2026-12-02 12:12:10 UTC  APPLY  places=16 changed=7 page_sha256=526dc47b3b0e598bf9c27bbb2de3493b7c4d225c98d62074aef6d588e6078bf4 answers_sha256=33ea6d982087ebff0d8376f9ad8ac064260651fb14133de8b4f9d00562f77abf unknown_commands=0
2026-12-02 12:12:10 UTC  DONE  all conditions hold
2026-12-02 12:13:14 UTC  DONE  all conditions hold
```
