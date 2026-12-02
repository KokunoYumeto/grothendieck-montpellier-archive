# How the run worked: Q23_12_23_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_12_23_089

Page: cote 23, scan 89. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:02 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=39
2026-12-02 11:47:19 UTC  CROP  P03 P03_c01.jpg scan_box=850,231,1029,307 size=700x297
2026-12-02 11:47:20 UTC  CROP  P09 P09_c01.jpg scan_box=1020,564,1551,658 size=700x124
2026-12-02 11:47:20 UTC  CROP  P14 P14_c01.jpg scan_box=1436,725,1688,827 size=700x283
2026-12-02 11:47:20 UTC  CROP  P15 P15_c01.jpg scan_box=268,901,426,983 size=700x363
2026-12-02 11:47:20 UTC  CROP  P16 P16_c01.jpg scan_box=439,901,558,980 size=700x465
2026-12-02 11:47:20 UTC  CROP  P19 P19_c01.jpg scan_box=288,1129,835,1242 size=700x145
2026-12-02 11:47:21 UTC  CROP  P22 P22_c01.jpg scan_box=878,1256,1361,1371 size=700x167
2026-12-02 11:47:21 UTC  CROP  P22 P22_c02.jpg scan_box=1339,1225,1749,1349 size=700x212
2026-12-02 11:47:21 UTC  CROP  P23 P23_c01.jpg scan_box=853,1329,1091,1419 size=700x265
2026-12-02 11:47:21 UTC  CROP  P25 P25_c01.jpg scan_box=324,1486,454,1570 size=700x452
2026-12-02 11:47:21 UTC  CROP  P26 P26_c01.jpg scan_box=331,1527,880,1638 size=700x142
2026-12-02 11:47:22 UTC  CROP  P27 P27_c01.jpg scan_box=1107,1471,1218,1564 size=700x586
2026-12-02 11:47:22 UTC  CROP  P28 P28_c01.jpg scan_box=1205,1501,1347,1605 size=700x513
2026-12-02 11:47:22 UTC  CROP  P29 P29_c01.jpg scan_box=362,1623,595,1710 size=700x261
2026-12-02 11:47:22 UTC  CROP  P30 P30_c01.jpg scan_box=1295,1579,1648,1662 size=700x165
2026-12-02 11:47:22 UTC  CROP  P33 P33_c01.jpg scan_box=710,1953,807,2042 size=700x642
2026-12-02 11:47:22 UTC  CROP  P35 P35_c01.jpg scan_box=525,2027,755,2105 size=700x237
2026-12-02 11:47:23 UTC  CROP  P36 P36_c01.jpg scan_box=1232,1984,1297,2055 size=641x700
2026-12-02 11:47:23 UTC  CROP  P38 P38_c01.jpg scan_box=1146,2052,1234,2132 size=700x636
2026-12-02 11:47:23 UTC  CROP  P39 P39_c01.jpg scan_box=1603,2034,1748,2122 size=700x425
2026-12-02 11:47:23 UTC  CROP  X01 X01_c01.jpg scan_box=762,405,1013,501 size=700x268 on=G02
2026-12-02 11:47:23 UTC  CROP  X02 X02_c01.jpg scan_box=742,582,953,675 size=700x309 on=G02
2026-12-02 11:49:01 UTC  READINGS  places=20 letters=39 seen_sha256=97e23f2c95aa33841335aaab4ebe2e0007eeda47e5e2eb5e46468672f350326d
2026-12-02 11:51:53 UTC  CROP  X02 X02_c02.jpg scan_box=954,1179,1258,1259 size=700x184 on=G03
2026-12-02 11:51:54 UTC  CROP  X03 X03_c01.jpg scan_box=1276,1269,1561,1427 size=700x388 on=G04
2026-12-02 11:51:54 UTC  CROP  P17 P17_c01.jpg scan_box=524,969,787,1062 size=700x248 on=G03
2026-12-02 11:53:31 UTC  APPLY  places=20 changed=11 page_sha256=7fa154b94f0010a39f0daf426bb5815649aa03bc819fde6b7dc7261701700e59 answers_sha256=7d9f8f85ff8bb49a6a17d3c81210c2f444d91e15a5a1ae1fdca98f38c4730ca1 unknown_commands=0
2026-12-02 11:53:32 UTC  DONE  all conditions hold
2026-12-02 12:07:10 UTC  APPLY  places=20 changed=11 page_sha256=7fa154b94f0010a39f0daf426bb5815649aa03bc819fde6b7dc7261701700e59 answers_sha256=60c8ad136737f7135caa8f8f8feda991800915a42119e483ce0a9605a3a2605e unknown_commands=0
2026-12-02 12:07:10 UTC  DONE  all conditions hold
2026-12-02 12:08:11 UTC  DONE  all conditions hold
```
