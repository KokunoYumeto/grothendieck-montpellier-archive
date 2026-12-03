# How the run worked: Q46_01_46_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_01_46_054

Page: cote 46, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 12:10:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 15 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:03:25 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=27
2026-12-03 12:04:38 UTC  CROP  P01 P01_c01.jpg scan_box=1063,76,1469,207 size=700x226
2026-12-03 12:04:38 UTC  CROP  P02 P02_c01.jpg scan_box=410,222,1005,302 size=700x94
2026-12-03 12:04:38 UTC  CROP  P03 P03_c01.jpg scan_box=1023,221,1175,286 size=700x299
2026-12-03 12:04:38 UTC  CROP  P04 P04_c01.jpg scan_box=319,321,612,416 size=700x227
2026-12-03 12:04:38 UTC  CROP  P05 P05_c01.jpg scan_box=340,456,449,540 size=700x539
2026-12-03 12:04:38 UTC  CROP  P06 P06_c01.jpg scan_box=743,442,949,524 size=700x279
2026-12-03 12:04:38 UTC  CROP  P08 P08_c01.jpg scan_box=866,626,983,706 size=700x479
2026-12-03 12:04:39 UTC  CROP  P09 P09_c01.jpg scan_box=1066,582,1291,673 size=700x283
2026-12-03 12:04:39 UTC  CROP  P11 P11_c01.jpg scan_box=612,720,771,787 size=700x295
2026-12-03 12:04:39 UTC  CROP  P12 P12_c01.jpg scan_box=1069,706,1358,784 size=700x189
2026-12-03 12:04:39 UTC  CROP  P13 P13_c01.jpg scan_box=871,792,1120,874 size=700x231
2026-12-03 12:04:39 UTC  CROP  P14 P14_c01.jpg scan_box=715,888,1097,996 size=700x198
2026-12-03 12:04:39 UTC  CROP  P14 P14_c02.jpg scan_box=711,1000,1157,1163 size=700x256
2026-12-03 12:04:39 UTC  CROP  P17 P17_c01.jpg scan_box=1316,1161,1636,1257 size=700x210
2026-12-03 12:04:40 UTC  CROP  P18 P18_c01.jpg scan_box=1484,1085,1665,1181 size=700x371
2026-12-03 12:04:40 UTC  CROP  P21 P21_c01.jpg scan_box=1002,1461,1244,1547 size=700x249
2026-12-03 12:04:40 UTC  CROP  P22 P22_c01.jpg scan_box=1216,1555,1464,1660 size=700x296
2026-12-03 12:04:40 UTC  CROP  P23 P23_c01.jpg scan_box=1501,1566,1668,1647 size=700x340
2026-12-03 12:04:40 UTC  CROP  P24 P24_c01.jpg scan_box=324,1348,819,1638 size=700x410 on=G03
2026-12-03 12:04:40 UTC  CROP  P24 P24_c02.jpg scan_box=342,1432,427,1520 size=676x700 on=G03
2026-12-03 12:04:40 UTC  CROP  P25 P25_c01.jpg scan_box=386,1697,685,1785 size=700x206
2026-12-03 12:04:41 UTC  CROP  P26 P26_c01.jpg scan_box=518,1914,779,2002 size=700x236
2026-12-03 12:04:41 UTC  CROP  P26 P26_c02.jpg scan_box=192,1836,532,1935 size=700x204
2026-12-03 12:04:41 UTC  CROP  P27 P27_c01.jpg scan_box=1098,1872,1338,1967 size=700x277
2026-12-03 12:04:41 UTC  CROP  P27 P27_c02.jpg scan_box=1267,1966,1575,2077 size=700x252
2026-12-03 12:04:41 UTC  CROP  P28 P28_c01.jpg scan_box=58,801,295,1061 size=638x700 on=page.jpg
2026-12-03 12:04:41 UTC  CROP  P29 P29_c01.jpg scan_box=301,1936,637,2100 size=700x342 on=G04
2026-12-03 12:06:42 UTC  READINGS  places=23 letters=39 seen_sha256=e682479b0e0c0abc3af269bc026a8d96ec75246bd65065f79b3ed1159b62f2ca
2026-12-03 12:08:03 UTC  CROP  P14 P14_c03.jpg scan_box=743,882,861,988 size=700x629
2026-12-03 12:08:04 UTC  CROP  P29 P29_c02.jpg scan_box=363,2011,637,2100 size=700x227 on=G04
2026-12-03 12:10:50 UTC  APPLY  places=23 changed=20 page_sha256=455300e3ba5421140b96078c577f3779688b6f246aaf703d991a197ba25a91fe answers_sha256=8155cff89205ce88f547444dc36fbd68a7a43bb165a6a159da2fba3642a98132 unknown_commands=0
2026-12-03 12:10:50 UTC  DONE  all conditions hold
```
