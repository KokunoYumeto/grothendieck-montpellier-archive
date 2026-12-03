# How the run worked: Q157x3_30_157-3_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_30_157-3_148

Page: cote 157-3, scan 148. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:29 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=28
2026-12-03 15:41:52 UTC  CROP  P02 P02_c01.jpg scan_box=1124,165,1269,242 size=700x372
2026-12-03 15:41:52 UTC  CROP  P05 P05_c01.jpg scan_box=522,355,874,480 size=700x249
2026-12-03 15:41:53 UTC  CROP  P06 P06_c01.jpg scan_box=666,573,863,662 size=700x316 on=G01
2026-12-03 15:41:53 UTC  CROP  P07 P07_c01.jpg scan_box=210,679,886,803 size=700x128
2026-12-03 15:41:53 UTC  CROP  P13 P13_c01.jpg scan_box=798,1215,1028,1336 size=700x368
2026-12-03 15:41:53 UTC  CROP  P15 P15_c01.jpg scan_box=476,1314,637,1456 size=700x617 on=G03
2026-12-03 15:41:54 UTC  CROP  P16 P16_c01.jpg scan_box=1084,1120,1499,1311 size=700x322
2026-12-03 15:41:54 UTC  CROP  P17 P17_c01.jpg scan_box=206,1428,673,1523 size=700x142 on=G03
2026-12-03 15:41:54 UTC  CROP  P17 P17_c02.jpg scan_box=668,1355,1081,1502 size=700x249 on=G03
2026-12-03 15:41:54 UTC  CROP  P18 P18_c01.jpg scan_box=204,1518,573,1622 size=700x197 on=G03
2026-12-03 15:41:54 UTC  CROP  P21 P21_c01.jpg scan_box=339,1829,551,1935 size=700x350
2026-12-03 15:41:55 UTC  CROP  P22 P22_c01.jpg scan_box=173,2026,456,2146 size=700x297
2026-12-03 15:41:55 UTC  CROP  P23 P23_c01.jpg scan_box=447,1950,755,2057 size=700x243
2026-12-03 15:41:55 UTC  CROP  P24 P24_c01.jpg scan_box=1165,1870,1542,2006 size=700x253
2026-12-03 15:41:55 UTC  CROP  P25 P25_c01.jpg scan_box=53,2103,366,2194 size=700x204
2026-12-03 15:41:56 UTC  CROP  P31 P31_c01.jpg scan_box=18,1524,471,1962 size=700x677 on=G03
2026-12-03 15:41:56 UTC  CROP  P31 P31_c02.jpg scan_box=409,1413,908,1871 size=700x642 on=G03
2026-12-03 15:41:56 UTC  CROP  P31 P31_c03.jpg scan_box=13,1928,463,2341 size=700x642 on=G03
2026-12-03 15:43:02 UTC  CROP  P16 P16_c02.jpg scan_box=1109,1188,1497,1379 size=700x345
2026-12-03 15:45:03 UTC  READINGS  places=15 letters=15 seen_sha256=c713fdff7e346ba55bba4e16fa6992c6468c4f6ea8e35a0a414a6e8500448695
2026-12-03 15:47:12 UTC  CROP  X01 X01_c01.jpg scan_box=1082,1050,1248,1147 size=700x409 on=G02
2026-12-03 15:47:12 UTC  CROP  X02 X02_c01.jpg scan_box=805,1183,1056,1293 size=700x307 on=G02
2026-12-03 15:47:12 UTC  CROP  X03 X03_c01.jpg scan_box=1183,1573,1409,1679 size=700x328 on=G03
2026-12-03 15:47:12 UTC  CROP  X04 X04_c01.jpg scan_box=424,2198,619,2335 size=700x492 on=G03
2026-12-03 15:49:39 UTC  APPLY  places=15 changed=17 page_sha256=41c1155bafa4df496568bc914bb1749d94f8388616d1cdf87d22f58bff7eed59 answers_sha256=d155f268f66a85a267155a94429d9cb21a7fe5a543752f1db3351a463a293a82 unknown_commands=0
2026-12-03 15:49:40 UTC  DONE  all conditions hold
```
