# How the run worked: MT34A_34_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run MT34A_34_117

Page: cote 34, scan 117. Written by tools/done.py from out/progress.log, 2026-12-01 14:48:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:25:12 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=13
2026-12-01 14:25:33 UTC  CROP  P03 P03_c01.jpg scan_box=273,232,654,314 size=700x151
2026-12-01 14:25:34 UTC  CROP  P05 P05_c01.jpg scan_box=706,424,934,520 size=700x295
2026-12-01 14:25:35 UTC  CROP  P05 P05_c02.jpg scan_box=938,423,1126,513 size=700x335
2026-12-01 14:25:35 UTC  CROP  P05 P05_c03.jpg scan_box=729,516,1162,611 size=700x154
2026-12-01 14:25:36 UTC  CROP  P06 P06_c01.jpg scan_box=1335,379,1562,516 size=700x422
2026-12-01 14:25:36 UTC  CROP  P07 P07_c01.jpg scan_box=499,645,646,712 size=700x319
2026-12-01 14:25:37 UTC  CROP  P10 P10_c01.jpg scan_box=646,972,865,1074 size=700x326
2026-12-01 14:25:37 UTC  CROP  P10 P10_c02.jpg scan_box=1060,949,1435,1085 size=700x254
2026-12-01 14:25:38 UTC  CROP  P11 P11_c01.jpg scan_box=276,1036,576,1138 size=700x238
2026-12-01 14:25:39 UTC  CROP  P11 P11_c02.jpg scan_box=615,1049,1092,1135 size=700x126
2026-12-01 14:25:39 UTC  CROP  P12 P12_c01.jpg scan_box=597,1209,766,1275 size=700x273
2026-12-01 14:25:40 UTC  CROP  P12 P12_c02.jpg scan_box=809,1202,1192,1311 size=700x199
2026-12-01 14:25:40 UTC  CROP  P13 P13_c01.jpg scan_box=786,1334,880,1393 size=700x439
2026-12-01 14:25:51 UTC  CROP  P14 P14_c01.jpg scan_box=657,1375,943,1433 size=700x142
2026-12-01 14:25:51 UTC  CROP  P14 P14_c02.jpg scan_box=994,1364,1237,1433 size=700x199
2026-12-01 14:25:52 UTC  CROP  P15 P15_c01.jpg scan_box=941,1426,1069,1470 size=700x241
2026-12-01 14:25:52 UTC  CROP  P16 P16_c01.jpg scan_box=331,1511,685,1607 size=700x190
2026-12-01 14:25:53 UTC  CROP  P16 P16_c02.jpg scan_box=692,1512,932,1629 size=700x341
2026-12-01 14:25:54 UTC  CROP  P16 P16_c03.jpg scan_box=967,1501,1327,1596 size=700x185
2026-12-01 14:25:55 UTC  CROP  P18 P18_c01.jpg scan_box=623,1703,968,1780 size=700x156
2026-12-01 14:25:55 UTC  CROP  P18 P18_c02.jpg scan_box=1020,1710,1288,1794 size=700x219
2026-12-01 14:25:56 UTC  CROP  P19 P19_c01.jpg scan_box=1173,1723,1645,1858 size=700x200
2026-12-01 14:25:56 UTC  CROP  P19 P19_c02.jpg scan_box=519,1813,982,1881 size=700x103
2026-12-01 14:26:23 UTC  READINGS  places=13 letters=25 seen_sha256=9572e937b07bde8d0c4226438230145e583e557d2c1e955c1bad5a24bd47e111
2026-12-01 14:26:47 UTC  CROP  P03 P03_c02.jpg scan_box=670,233,850,291 size=700x226
2026-12-01 14:26:47 UTC  CROP  P05 P05_c04.jpg scan_box=805,439,944,500 size=700x307
2026-12-01 14:26:48 UTC  CROP  P10 P10_c03.jpg scan_box=755,1031,858,1092 size=700x415
2026-12-01 14:26:48 UTC  CROP  P11 P11_c03.jpg scan_box=739,1052,1013,1122 size=700x179
2026-12-01 14:26:49 UTC  CROP  P13 P13_c02.jpg scan_box=765,1330,882,1390 size=700x359
2026-12-01 14:26:49 UTC  CROP  P14 P14_c03.jpg scan_box=832,1367,949,1424 size=700x341
2026-12-01 14:26:50 UTC  CROP  P16 P16_c04.jpg scan_box=221,1538,303,1609 size=700x606
2026-12-01 14:26:51 UTC  CROP  P19 P19_c03.jpg scan_box=1466,1734,1637,1816 size=700x336
2026-12-01 14:27:24 UTC  CROP  P11 P11_c04.jpg scan_box=265,1088,575,1199 size=700x251
2026-12-01 14:28:32 UTC  APPLY  places=13 changed=8 page_sha256=f690395c3822f06f8e2664a8fe8623337ddad9ea94004811be584baff85ae48a answers_sha256=b4ba24c2588280f20eb765d6a22c98325fbdf44234909b7f4b76c4b6aef4e191 unknown_commands=0
2026-12-01 14:28:32 UTC  DONE  all conditions hold
2026-12-01 14:29:22 UTC  APPLY  places=13 changed=8 page_sha256=aee280f083c44317521ad00c2ff132e664a6a2eca45adcfcb8c9c85a73ba2968 answers_sha256=c3a32525873c9e376634a86ac46bb4edf7cdf14cef1a706389d4a3524c355b90 unknown_commands=0
2026-12-01 14:29:23 UTC  DONE  all conditions hold
2026-12-01 14:47:52 UTC  APPLY  places=13 changed=8 page_sha256=aee280f083c44317521ad00c2ff132e664a6a2eca45adcfcb8c9c85a73ba2968 answers_sha256=2c0312d0d9405947c2e55e5c1a3731e4ad2e7b98b9ef641572199fc54af31374 unknown_commands=0
2026-12-01 14:47:52 UTC  DONE  all conditions hold
2026-12-01 14:48:07 UTC  DONE  all conditions hold
```
