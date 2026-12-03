# How the run worked: Q157x1_31_157-1_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_31_157-1_158

Page: cote 157-1, scan 158. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 9 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:08 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=33
2026-12-03 15:29:33 UTC  CROP  P03 P03_c01.jpg scan_box=1244,89,1663,157 size=700x114
2026-12-03 15:29:34 UTC  CROP  P05 P05_c01.jpg scan_box=1207,131,1392,196 size=700x246
2026-12-03 15:29:34 UTC  CROP  P06 P06_c01.jpg scan_box=1059,160,1309,275 size=700x322
2026-12-03 15:29:35 UTC  CROP  P07 P07_c01.jpg scan_box=633,258,921,335 size=700x187
2026-12-03 15:29:35 UTC  CROP  P08 P08_c01.jpg scan_box=1180,236,1657,323 size=700x128
2026-12-03 15:29:36 UTC  CROP  P09 P09_c01.jpg scan_box=298,321,893,417 size=700x113
2026-12-03 15:29:37 UTC  CROP  P10 P10_c01.jpg scan_box=542,387,639,455 size=700x491
2026-12-03 15:29:38 UTC  CROP  P12 P12_c01.jpg scan_box=652,492,805,584 size=700x421
2026-12-03 15:29:38 UTC  CROP  P13 P13_c01.jpg scan_box=514,594,750,670 size=700x225
2026-12-03 15:29:39 UTC  CROP  P14 P14_c01.jpg scan_box=1364,526,1666,625 size=700x229
2026-12-03 15:29:40 UTC  CROP  P16 P16_c01.jpg scan_box=363,821,753,956 size=700x242
2026-12-03 15:29:41 UTC  CROP  P20 P20_c01.jpg scan_box=1243,1008,1437,1122 size=700x411
2026-12-03 15:29:41 UTC  CROP  P21 P21_c01.jpg scan_box=1129,1094,1421,1190 size=700x230
2026-12-03 15:29:42 UTC  CROP  P22 P22_c01.jpg scan_box=376,1249,1061,1403 size=700x157
2026-12-03 15:29:42 UTC  CROP  P27 P27_c01.jpg scan_box=661,1683,1076,1776 size=700x157
2026-12-03 15:29:43 UTC  CROP  P28 P28_c01.jpg scan_box=446,1849,696,1939 size=700x252
2026-12-03 15:29:43 UTC  CROP  P30 P30_c01.jpg scan_box=1322,2014,1653,2114 size=700x211
2026-12-03 15:29:44 UTC  CROP  P31 P31_c01.jpg scan_box=890,2161,1061,2240 size=700x323 on=G04
2026-12-03 15:29:44 UTC  CROP  P31 P31_c02.jpg scan_box=1000,2158,1167,2232 size=700x310 on=G04
2026-12-03 15:29:45 UTC  CROP  P33 P33_c01.jpg scan_box=1295,2198,1667,2343 size=700x273
2026-12-03 15:29:46 UTC  CROP  P37 P37_c01.jpg scan_box=128,1855,471,2142 size=700x586
2026-12-03 15:29:46 UTC  CROP  P38 P38_c01.jpg scan_box=30,2068,377,2314 size=700x496
2026-12-03 15:31:18 UTC  CROP  P30 P30_c02.jpg scan_box=1419,1955,1639,2048 size=700x296 on=G03
2026-12-03 15:31:18 UTC  CROP  P14 P14_c02.jpg scan_box=320,646,534,756 size=700x360 on=G02
2026-12-03 15:32:10 UTC  READINGS  places=21 letters=21 seen_sha256=01686e15228cf04f5f1e17bf9f41fcd92ba3c1b2a708ffd8f61e7b25bb1f66eb
2026-12-03 15:34:56 UTC  CROP  P37 P37_c02.jpg scan_box=67,1263,309,1509 size=689x700 on=G02
2026-12-03 15:34:56 UTC  CROP  X01 X01_c01.jpg scan_box=792,1203,946,1292 size=700x405 on=G02
2026-12-03 15:37:23 UTC  APPLY  places=21 changed=14 page_sha256=ffc66287683125efdc49e176488c5f6a56c93a0b4b023bea47c7b10a21d9e181 answers_sha256=02d8b812c7c0045fc2b2ca9a3d733e8bb0c2699d492e1c0b637037305b5e9e55 unknown_commands=0
2026-12-03 15:37:23 UTC  DONE  all conditions hold
2026-12-03 15:54:36 UTC  DONE  all conditions hold
```
