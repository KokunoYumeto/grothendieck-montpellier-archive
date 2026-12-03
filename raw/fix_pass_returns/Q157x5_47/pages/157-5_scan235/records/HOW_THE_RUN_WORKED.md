# How the run worked: Q157x5_47_157-5_235

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_47_157-5_235

Page: cote 157-5, scan 235. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| mine | 16 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:37 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=29
2026-12-03 15:27:03 UTC  CROP  P01 P01_c01.jpg scan_box=702,32,781,108 size=700x673
2026-12-03 15:27:04 UTC  CROP  P02 P02_c01.jpg scan_box=200,130,342,224 size=700x463
2026-12-03 15:27:04 UTC  CROP  P05 P05_c01.jpg scan_box=204,466,347,555 size=700x436
2026-12-03 15:27:04 UTC  CROP  P06 P06_c01.jpg scan_box=1148,463,1343,554 size=700x327
2026-12-03 15:27:04 UTC  CROP  P09 P09_c01.jpg scan_box=1080,711,1190,806 size=700x605
2026-12-03 15:27:05 UTC  CROP  P10 P10_c01.jpg scan_box=1172,757,1240,826 size=690x700
2026-12-03 15:27:05 UTC  CROP  P11 P11_c01.jpg scan_box=553,839,986,945 size=700x171
2026-12-03 15:27:05 UTC  CROP  P14 P14_c01.jpg scan_box=365,955,505,1085 size=700x650
2026-12-03 15:27:06 UTC  CROP  P15 P15_c01.jpg scan_box=1263,857,1412,967 size=700x517
2026-12-03 15:27:06 UTC  CROP  P16 P16_c01.jpg scan_box=976,987,1084,1087 size=700x648
2026-12-03 15:27:06 UTC  CROP  P18 P18_c01.jpg scan_box=842,1072,1106,1175 size=700x273
2026-12-03 15:27:06 UTC  CROP  P20 P20_c01.jpg scan_box=1277,1025,1497,1135 size=700x350
2026-12-03 15:27:07 UTC  CROP  P21 P21_c01.jpg scan_box=1421,1202,1607,1304 size=700x384
2026-12-03 15:27:07 UTC  CROP  P23 P23_c01.jpg scan_box=982,1342,1080,1464 size=562x700
2026-12-03 15:27:07 UTC  CROP  P25 P25_c01.jpg scan_box=355,1527,515,1626 size=700x433
2026-12-03 15:27:08 UTC  CROP  P26 P26_c01.jpg scan_box=875,1570,1036,1692 size=700x530 on=G03
2026-12-03 15:27:08 UTC  CROP  P27 P27_c01.jpg scan_box=667,1780,886,1931 size=700x483
2026-12-03 15:27:08 UTC  CROP  P28 P28_c01.jpg scan_box=930,1926,1067,2040 size=700x582
2026-12-03 15:27:08 UTC  CROP  P29 P29_c01.jpg scan_box=849,2100,1012,2207 size=700x460
2026-12-03 15:27:26 UTC  CROP  P23 P23_c02.jpg scan_box=923,1368,1003,1459 size=615x700 on=G03
2026-12-03 15:28:20 UTC  READINGS  places=19 letters=19 seen_sha256=463bbbd161eacc3a35dcf0be32f4dc061225d091a57ee579e2b5974fe5a4c9c6
2026-12-03 15:29:53 UTC  CROP  P26 P26_c02.jpg scan_box=1013,1637,1086,1693 size=700x537 on=G03
2026-12-03 15:29:54 UTC  CROP  P28 P28_c02.jpg scan_box=573,1975,925,2139 size=700x326
2026-12-03 15:29:54 UTC  CROP  X01 X01_c01.jpg scan_box=610,1250,701,1312 size=700x477 on=G03
2026-12-03 15:29:54 UTC  CROP  X02 X02_c01.jpg scan_box=1485,1395,1576,1479 size=700x646 on=G03
2026-12-03 15:29:54 UTC  CROP  X03 X03_c01.jpg scan_box=288,1929,402,2000 size=700x436 on=G03
2026-12-03 15:31:42 UTC  APPLY  places=19 changed=20 page_sha256=668b88823f7a623452c5a02969ac4d48dff79c70c7a17617dc048d7b13081693 answers_sha256=71654f5c7362f1f9eb8a0c818d134964fc2c8c1c1979525854d8978bc70b7014 unknown_commands=0
2026-12-03 15:31:42 UTC  DONE  all conditions hold
```
