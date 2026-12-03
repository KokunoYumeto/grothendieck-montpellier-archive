# How the run worked: Q156x7_20_156-7_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_20_156-7_106

Page: cote 156-7, scan 106. Written by tools/done.py from out/progress.log, 2026-12-03 12:08:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:59:33 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=31
2026-12-03 12:00:49 UTC  CROP  P02 P02_c01.jpg scan_box=562,275,724,368 size=700x402
2026-12-03 12:00:49 UTC  CROP  P03 P03_c01.jpg scan_box=954,269,1040,339 size=700x570
2026-12-03 12:00:49 UTC  CROP  P04 P04_c01.jpg scan_box=312,443,505,529 size=700x312
2026-12-03 12:00:50 UTC  CROP  P05 P05_c01.jpg scan_box=809,419,950,508 size=700x442
2026-12-03 12:00:50 UTC  CROP  P06 P06_c01.jpg scan_box=560,525,789,606 size=700x248
2026-12-03 12:00:51 UTC  CROP  P07 P07_c01.jpg scan_box=303,619,517,712 size=700x304
2026-12-03 12:00:51 UTC  CROP  P08 P08_c01.jpg scan_box=1135,672,1410,754 size=700x209
2026-12-03 12:00:51 UTC  CROP  P12 P12_c01.jpg scan_box=322,861,600,946 size=700x214
2026-12-03 12:00:52 UTC  CROP  P14 P14_c01.jpg scan_box=1221,810,1438,890 size=700x258
2026-12-03 12:00:52 UTC  CROP  P15 P15_c01.jpg scan_box=350,956,521,1035 size=700x323
2026-12-03 12:00:53 UTC  CROP  P16 P16_c01.jpg scan_box=311,1026,455,1125 size=700x481
2026-12-03 12:00:53 UTC  CROP  P17 P17_c01.jpg scan_box=842,986,951,1077 size=700x584
2026-12-03 12:00:54 UTC  CROP  P18 P18_c01.jpg scan_box=663,1087,885,1174 size=700x274
2026-12-03 12:00:54 UTC  CROP  P19 P19_c01.jpg scan_box=1183,1089,1293,1143 size=700x344
2026-12-03 12:00:54 UTC  CROP  P20 P20_c01.jpg scan_box=945,1159,1043,1249 size=700x643
2026-12-03 12:00:55 UTC  CROP  P21 P21_c01.jpg scan_box=1170,1212,1355,1297 size=700x322
2026-12-03 12:00:55 UTC  CROP  P22 P22_c01.jpg scan_box=402,1477,560,1547 size=700x310
2026-12-03 12:00:56 UTC  CROP  P24 P24_c01.jpg scan_box=1008,1613,1223,1710 size=700x316
2026-12-03 12:00:56 UTC  CROP  P25 P25_c01.jpg scan_box=1362,1643,1537,1718 size=700x300
2026-12-03 12:00:56 UTC  CROP  P26 P26_c01.jpg scan_box=815,1755,995,1833 size=700x303
2026-12-03 12:00:57 UTC  CROP  P28 P28_c01.jpg scan_box=808,2019,1281,2114 size=700x141
2026-12-03 12:00:57 UTC  CROP  P29 P29_c01.jpg scan_box=1442,1979,1603,2047 size=700x296
2026-12-03 12:00:58 UTC  CROP  P30 P30_c01.jpg scan_box=423,2123,664,2218 size=700x276
2026-12-03 12:00:58 UTC  CROP  P30 P30_c02.jpg scan_box=1221,2204,1481,2308 size=700x280
2026-12-03 12:00:58 UTC  CROP  P31 P31_c01.jpg scan_box=698,2233,890,2323 size=700x328
2026-12-03 12:02:39 UTC  READINGS  places=24 letters=48 seen_sha256=00128fdb0f99ba05a4d0d5ff23bd1fae9176cd99336b0b3d2e6aa459c4e73d3d
2026-12-03 12:04:51 UTC  CROP  X01 X01_c01.jpg scan_box=708,21,817,94 size=700x469 on=G01
2026-12-03 12:04:51 UTC  CROP  P19 P19_c02.jpg scan_box=1195,1053,1288,1143 size=700x677 on=G03
2026-12-03 12:04:51 UTC  CROP  P25 P25_c02.jpg scan_box=345,1801,717,1922 size=700x228 on=G04
2026-12-03 12:04:52 UTC  CROP  X02 X02_c01.jpg scan_box=1068,424,1136,495 size=670x700 on=G01
2026-12-03 12:04:52 UTC  CROP  X03 X03_c01.jpg scan_box=811,353,1174,426 size=700x141 on=G01
2026-12-03 12:08:45 UTC  APPLY  places=24 changed=19 page_sha256=d13db6d7c276b788ffe4a7f60d8eaf967e06b3efcda2ef80ba306b20bc83bec3 answers_sha256=4e4a091e0bcdcd8bdac15a8beb68fc880027dc06bb56ef5c0c08ac9f53b590bc unknown_commands=0
2026-12-03 12:08:46 UTC  DONE  all conditions hold
```
