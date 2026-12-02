# How the run worked: Q111_03_111_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_03_111_013

Page: cote 111, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:17 UTC  PLACES  places=19 pictures=8 his=0 placed_by_map=36
2026-12-02 09:10:44 UTC  CROP  P01 P01_c01.jpg scan_box=930,61,1117,129 size=700x255
2026-12-02 09:10:44 UTC  CROP  P01 P01_c02.jpg scan_box=1108,51,1685,126 size=700x91
2026-12-02 09:10:44 UTC  CROP  P03 P03_c01.jpg scan_box=913,262,993,314 size=700x455
2026-12-02 09:10:45 UTC  CROP  P05 P05_c01.jpg scan_box=893,469,1031,536 size=700x340
2026-12-02 09:10:45 UTC  CROP  P07 P07_c01.jpg scan_box=441,625,573,679 size=700x286
2026-12-02 09:10:45 UTC  CROP  P08 P08_c01.jpg scan_box=594,620,819,684 size=700x199
2026-12-02 09:10:45 UTC  CROP  P09 P09_c01.jpg scan_box=1590,625,1694,674 size=700x330
2026-12-02 09:10:45 UTC  CROP  P10 P10_c01.jpg scan_box=714,761,992,828 size=700x169
2026-12-02 09:10:45 UTC  CROP  P11 P11_c01.jpg scan_box=287,835,434,895 size=700x286
2026-12-02 09:10:46 UTC  CROP  P12 P12_c01.jpg scan_box=1586,841,1687,887 size=700x319
2026-12-02 09:10:46 UTC  CROP  P13 P13_c01.jpg scan_box=663,1051,833,1104 size=700x218
2026-12-02 09:10:46 UTC  CROP  P16 P16_c01.jpg scan_box=285,1341,364,1399 size=700x514
2026-12-02 09:10:46 UTC  CROP  P17 P17_c01.jpg scan_box=611,1341,999,1395 size=700x97
2026-12-02 09:10:46 UTC  CROP  P18 P18_c01.jpg scan_box=569,1414,661,1470 size=700x426
2026-12-02 09:10:47 UTC  CROP  P21 P21_c01.jpg scan_box=1561,1414,1690,1460 size=700x250
2026-12-02 09:10:47 UTC  CROP  P22 P22_c01.jpg scan_box=641,1538,1074,1607 size=700x112
2026-12-02 09:10:47 UTC  CROP  P23 P23_c01.jpg scan_box=1302,1625,1355,1677 size=700x687
2026-12-02 09:10:47 UTC  CROP  P28 P28_c01.jpg scan_box=1460,1771,1597,1833 size=700x317
2026-12-02 09:10:47 UTC  CROP  P31 P31_c01.jpg scan_box=285,1909,673,1968 size=700x106 on=G08
2026-12-02 09:10:47 UTC  CROP  P32 P32_c01.jpg scan_box=1579,1918,1677,1972 size=700x386
2026-12-02 09:12:05 UTC  READINGS  places=19 letters=34 seen_sha256=c9a1caf2b588f986fea0010e57a01e874f1631225a40e4673ed26ebbff50175d
2026-12-02 09:12:27 UTC  CROP  P23 P23_c02.jpg scan_box=1317,1581,1439,1642 size=700x350
2026-12-02 09:12:27 UTC  CROP  P31 P31_c02.jpg scan_box=680,1909,942,1968 size=700x158
2026-12-02 09:16:22 UTC  APPLY  places=19 changed=4 page_sha256=53c4b22d1a16301472b533085dada98dabaef7a9c4e91ed5e69a27996a35f649 answers_sha256=66cc838097c8bc420d86d70c8e7f9721d02e7dd06382dbc6c423fee9d1e11178 unknown_commands=0
2026-12-02 09:16:22 UTC  DONE  all conditions hold
2026-12-02 09:47:52 UTC  DONE  all conditions hold
```
