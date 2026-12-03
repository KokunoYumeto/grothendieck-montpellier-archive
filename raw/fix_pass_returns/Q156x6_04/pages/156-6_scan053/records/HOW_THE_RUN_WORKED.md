# How the run worked: Q156x6_04_156-6_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_04_156-6_053

Page: cote 156-6, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 09:33:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:22:48 UTC  PLACES  places=25 pictures=5 his=5 placed_by_map=31
2026-12-03 09:24:06 UTC  CROP  P01 P01_c01.jpg scan_box=257,91,1349,211 size=700x77
2026-12-03 09:24:07 UTC  CROP  P02 P02_c01.jpg scan_box=986,139,1365,209 size=700x129
2026-12-03 09:24:07 UTC  CROP  P03 P03_c01.jpg scan_box=450,223,543,287 size=700x482
2026-12-03 09:24:07 UTC  CROP  P04 P04_c01.jpg scan_box=808,171,1638,268 size=700x82
2026-12-03 09:24:07 UTC  CROP  P05 P05_c01.jpg scan_box=1056,215,1297,293 size=700x227
2026-12-03 09:24:07 UTC  CROP  P07 P07_c01.jpg scan_box=452,398,643,467 size=700x253
2026-12-03 09:24:07 UTC  CROP  P08 P08_c01.jpg scan_box=730,391,944,472 size=700x265
2026-12-03 09:24:07 UTC  CROP  P11 P11_c01.jpg scan_box=586,459,997,541 size=700x140
2026-12-03 09:24:08 UTC  CROP  P12 P12_c01.jpg scan_box=1340,459,1611,529 size=700x181
2026-12-03 09:24:08 UTC  CROP  P15 P15_c01.jpg scan_box=1054,540,1209,651 size=700x501
2026-12-03 09:24:08 UTC  CROP  P18 P18_c01.jpg scan_box=247,764,629,881 size=700x214
2026-12-03 09:24:08 UTC  CROP  P19 P19_c01.jpg scan_box=811,838,966,919 size=700x366
2026-12-03 09:24:08 UTC  CROP  P20 P20_c01.jpg scan_box=1233,802,1641,903 size=700x173
2026-12-03 09:25:08 UTC  CROP  P11 P11_c02.jpg scan_box=747,458,846,526 size=700x481
2026-12-03 09:25:09 UTC  CROP  P21 P21_c01.jpg scan_box=591,1001,991,1089 size=700x154
2026-12-03 09:25:09 UTC  CROP  P22 P22_c01.jpg scan_box=446,1200,536,1260 size=700x467
2026-12-03 09:25:09 UTC  CROP  P23 P23_c01.jpg scan_box=461,1456,649,1534 size=700x290
2026-12-03 09:25:09 UTC  CROP  P23 P23_c02.jpg scan_box=797,1411,1163,1512 size=700x193
2026-12-03 09:25:09 UTC  CROP  P23 P23_c03.jpg scan_box=612,1333,969,1455 size=700x239
2026-12-03 09:25:09 UTC  CROP  P24 P24_c01.jpg scan_box=282,1567,649,1696 size=700x246
2026-12-03 09:25:09 UTC  CROP  P25 P25_c01.jpg scan_box=314,1766,617,1879 size=700x261
2026-12-03 09:25:10 UTC  CROP  P26 P26_c01.jpg scan_box=534,1848,809,1935 size=700x221
2026-12-03 09:25:10 UTC  CROP  P27 P27_c01.jpg scan_box=928,1992,1258,2094 size=700x216
2026-12-03 09:25:10 UTC  CROP  P28 P28_c01.jpg scan_box=1290,1962,1605,2072 size=700x244
2026-12-03 09:25:10 UTC  CROP  P29 P29_c01.jpg scan_box=334,2095,910,2234 size=700x169
2026-12-03 09:25:10 UTC  CROP  P30 P30_c01.jpg scan_box=329,2246,443,2305 size=700x362
2026-12-03 09:25:10 UTC  CROP  P31 P31_c01.jpg scan_box=1373,2198,1643,2275 size=700x200
2026-12-03 09:25:10 UTC  CROP  P32 P32_c01.jpg scan_box=11,1394,331,1780 size=580x700 on=page.jpg
2026-12-03 09:25:35 UTC  CROP  P32 P32_c02.jpg scan_box=14,1272,390,1767 size=532x700 on=G04
2026-12-03 09:27:11 UTC  READINGS  places=25 letters=48 seen_sha256=fc007145828abce5880a7ab327ad1d6c1753c2ca949b4d336e70b9b752f7285f
2026-12-03 09:30:57 UTC  APPLY  places=25 changed=14 page_sha256=c2cde2ea58a8e99243f32a1c769ab3cad501bced0ca0b89e0121793d533065a5 answers_sha256=cea5904421e5bf19cfd7f6912b51485144c0f2887708d958be25d664df787a9c unknown_commands=0
2026-12-03 09:30:57 UTC  DONE  all conditions hold
2026-12-03 09:33:10 UTC  DONE  all conditions hold
```
