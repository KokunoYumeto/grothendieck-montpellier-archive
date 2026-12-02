# How the run worked: Q118_03_118_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_03_118_031

Page: cote 118, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:29:04 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=33
2026-12-02 11:30:52 UTC  CROP  P02 P02_c01.jpg scan_box=1210,82,1480,205 size=700x319
2026-12-02 11:30:53 UTC  CROP  P06 P06_c01.jpg scan_box=1474,347,1578,412 size=700x438
2026-12-02 11:30:53 UTC  CROP  P07 P07_c01.jpg scan_box=467,521,827,699 size=700x346
2026-12-02 11:30:53 UTC  CROP  P08 P08_c01.jpg scan_box=1132,562,1413,644 size=700x204
2026-12-02 11:30:53 UTC  CROP  P09 P09_c01.jpg scan_box=467,709,874,833 size=700x213
2026-12-02 11:30:53 UTC  CROP  P10 P10_c01.jpg scan_box=1568,686,1740,826 size=700x570
2026-12-02 11:30:54 UTC  CROP  P11 P11_c01.jpg scan_box=1227,843,1338,912 size=700x435
2026-12-02 11:30:54 UTC  CROP  P12 P12_c01.jpg scan_box=390,969,769,1062 size=700x172
2026-12-02 11:30:54 UTC  CROP  P14 P14_c01.jpg scan_box=1245,1086,1367,1161 size=700x430
2026-12-02 11:30:54 UTC  CROP  P15 P15_c01.jpg scan_box=1553,1038,1737,1182 size=700x548
2026-12-02 11:30:54 UTC  CROP  P16 P16_c01.jpg scan_box=294,1204,571,1332 size=700x323
2026-12-02 11:30:55 UTC  CROP  P17 P17_c01.jpg scan_box=296,1334,561,1456 size=700x322
2026-12-02 11:30:55 UTC  CROP  P18 P18_c01.jpg scan_box=1373,1254,1683,1426 size=700x388
2026-12-02 11:30:55 UTC  CROP  P19 P19_c01.jpg scan_box=1267,1459,1604,1611 size=700x316
2026-12-02 11:30:55 UTC  CROP  P23 P23_c01.jpg scan_box=1580,1669,1755,1780 size=700x444
2026-12-02 11:30:55 UTC  CROP  P25 P25_c01.jpg scan_box=1148,1839,1315,1917 size=700x327
2026-12-02 11:30:55 UTC  CROP  P28 P28_c01.jpg scan_box=1047,1968,1298,2064 size=700x268
2026-12-02 11:30:56 UTC  CROP  P29 P29_c01.jpg scan_box=724,2060,914,2152 size=700x339
2026-12-02 11:30:56 UTC  CROP  P30 P30_c01.jpg scan_box=604,2099,774,2190 size=700x375
2026-12-02 11:30:56 UTC  CROP  P31 P31_c01.jpg scan_box=1341,2106,1543,2176 size=700x243
2026-12-02 11:30:56 UTC  CROP  P36 P36_c01.jpg scan_box=39,2096,180,2224 size=700x635
2026-12-02 11:31:52 UTC  CROP  P02 P02_c02.jpg scan_box=1020,81,1131,193 size=694x700
2026-12-02 11:31:52 UTC  CROP  P23 P23_c02.jpg scan_box=1351,1662,1606,1775 size=700x310
2026-12-02 11:32:22 UTC  READINGS  places=22 letters=43 seen_sha256=bd4c4634e404875784b9990a33f5b5f651ab743e3402b1e4d0b7bf57d8be8d54
2026-12-02 11:33:26 UTC  CROP  P04 P04_c01.jpg scan_box=1037,221,1352,286 size=700x144
2026-12-02 11:33:26 UTC  CROP  P36 P36_c02.jpg scan_box=35,910,296,1190 size=652x700
2026-12-02 11:34:09 UTC  CROP  X01 X01_c01.jpg scan_box=111,1562,265,1721 size=678x700 on=G03
2026-12-02 11:36:08 UTC  APPLY  places=22 changed=14 page_sha256=112f25509745989d5f408999daf3d56aa8d3d69efd2275b37b681a34329e9beb answers_sha256=139317a4b9ff19c2c005d5a12e7b78901f74e115fe99de4ea035f04cdc47f56b unknown_commands=0
2026-12-02 11:36:08 UTC  DONE  all conditions hold
2026-12-02 12:01:39 UTC  DONE  all conditions hold
```
