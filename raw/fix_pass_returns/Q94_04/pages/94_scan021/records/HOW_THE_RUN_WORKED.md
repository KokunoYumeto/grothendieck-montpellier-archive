# How the run worked: Q94_04_94_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_04_94_021

Page: cote 94, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:34 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 11:45:31 UTC  CROP  P01 P01_c01.jpg scan_box=421,48,515,122 size=700x551
2026-12-02 11:45:31 UTC  CROP  P02 P02_c01.jpg scan_box=1117,18,1354,110 size=700x272
2026-12-02 11:45:31 UTC  CROP  P03 P03_c01.jpg scan_box=816,215,1013,295 size=700x284
2026-12-02 11:45:32 UTC  CROP  P04 P04_c01.jpg scan_box=1140,217,1426,301 size=700x206
2026-12-02 11:45:32 UTC  CROP  P06 P06_c01.jpg scan_box=618,389,946,475 size=700x184
2026-12-02 11:45:32 UTC  CROP  P06 P06_c02.jpg scan_box=1095,370,1446,473 size=700x205
2026-12-02 11:45:32 UTC  CROP  P07 P07_c01.jpg scan_box=557,785,679,876 size=700x522
2026-12-02 11:45:33 UTC  CROP  P07 P07_c02.jpg scan_box=970,766,1231,857 size=700x244
2026-12-02 11:45:33 UTC  CROP  P08 P08_c01.jpg scan_box=253,918,479,982 size=700x198
2026-12-02 11:45:33 UTC  CROP  P09 P09_c01.jpg scan_box=977,919,1095,998 size=700x469
2026-12-02 11:45:33 UTC  CROP  P10 P10_c01.jpg scan_box=1386,903,1585,983 size=700x281
2026-12-02 11:45:33 UTC  CROP  P12 P12_c01.jpg scan_box=1153,1066,1251,1132 size=700x471
2026-12-02 11:45:34 UTC  CROP  P13 P13_c01.jpg scan_box=991,1160,1249,1245 size=700x231
2026-12-02 11:45:34 UTC  CROP  P14 P14_c01.jpg scan_box=908,1291,992,1362 size=700x592
2026-12-02 11:45:34 UTC  CROP  P15 P15_c01.jpg scan_box=1037,1284,1227,1369 size=700x313
2026-12-02 11:45:34 UTC  CROP  P16 P16_c01.jpg scan_box=280,1366,515,1463 size=700x289
2026-12-02 11:45:34 UTC  CROP  P17 P17_c01.jpg scan_box=628,1355,843,1417 size=700x202
2026-12-02 11:45:34 UTC  CROP  P18 P18_c01.jpg scan_box=733,1392,1076,1560 size=700x343
2026-12-02 11:45:35 UTC  CROP  P18 P18_c02.jpg scan_box=1074,1377,1367,1533 size=700x373
2026-12-02 11:45:35 UTC  CROP  P19 P19_c01.jpg scan_box=1087,1501,1329,1658 size=700x454
2026-12-02 11:45:35 UTC  CROP  P19 P19_c02.jpg scan_box=570,1590,941,1669 size=700x149
2026-12-02 11:45:35 UTC  CROP  P20 P20_c01.jpg scan_box=517,1669,727,1741 size=700x240
2026-12-02 11:45:35 UTC  CROP  P21 P21_c01.jpg scan_box=694,1711,1030,1804 size=700x194
2026-12-02 11:47:21 UTC  READINGS  places=19 letters=37 seen_sha256=27b3b3e5249400180626ec66dd1afdf17b11560a98d672aad2c4090e09d38b5d
2026-12-02 11:48:21 UTC  CROP  P06 P06_c03.jpg scan_box=1427,377,1540,473 size=700x595
2026-12-02 11:48:21 UTC  CROP  P13 P13_c02.jpg scan_box=667,1189,798,1268 size=700x422
2026-12-02 11:48:21 UTC  CROP  P14 P14_c02.jpg scan_box=277,1293,497,1383 size=700x286
2026-12-02 11:50:08 UTC  APPLY  places=19 changed=8 page_sha256=968288d1b3578ab7e38c89f6b88afa40bef9351fc1c95bbcd4faefeeefe57d9f answers_sha256=eede4abee798ff26810147be0538e10b91c5acf15fb2dc72fb98cd1237652420 unknown_commands=0
2026-12-02 11:50:08 UTC  DONE  all conditions hold
2026-12-02 12:05:55 UTC  DONE  all conditions hold
```
