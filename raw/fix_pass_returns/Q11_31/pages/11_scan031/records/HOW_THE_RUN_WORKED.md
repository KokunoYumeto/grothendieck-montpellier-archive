# How the run worked: Q11_31_11_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_31_11_031

Page: cote 11, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:18 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=17
2026-12-02 09:05:43 UTC  CROP  P02 P02_c01.jpg scan_box=935,72,1210,165 size=700x237
2026-12-02 09:05:43 UTC  CROP  P06 P06_c01.jpg scan_box=446,493,810,751 size=700x496
2026-12-02 09:05:44 UTC  CROP  P06 P06_c02.jpg scan_box=818,491,1373,734 size=700x306
2026-12-02 09:05:44 UTC  CROP  P07 P07_c01.jpg scan_box=925,775,1171,864 size=700x253
2026-12-02 09:05:44 UTC  CROP  P08 P08_c01.jpg scan_box=250,992,522,1163 size=700x440
2026-12-02 09:05:44 UTC  CROP  P09 P09_c01.jpg scan_box=878,893,1326,992 size=700x155
2026-12-02 09:05:45 UTC  CROP  P09 P09_c02.jpg scan_box=886,994,1392,1091 size=700x134
2026-12-02 09:05:45 UTC  CROP  P10 P10_c01.jpg scan_box=342,1169,675,1276 size=700x225
2026-12-02 09:05:45 UTC  CROP  P10 P10_c02.jpg scan_box=514,1259,778,1436 size=700x469
2026-12-02 09:05:45 UTC  CROP  P10 P10_c03.jpg scan_box=344,1395,525,1468 size=700x282
2026-12-02 09:05:45 UTC  CROP  P12 P12_c01.jpg scan_box=837,1255,1197,1448 size=700x375
2026-12-02 09:05:45 UTC  CROP  P12 P12_c02.jpg scan_box=1159,1240,1584,1448 size=700x343
2026-12-02 09:05:46 UTC  CROP  P13 P13_c01.jpg scan_box=176,1475,440,1590 size=700x305
2026-12-02 09:05:46 UTC  CROP  P14 P14_c01.jpg scan_box=190,1487,1015,1589 size=700x87
2026-12-02 09:05:46 UTC  CROP  P15 P15_c01.jpg scan_box=192,1641,524,1801 size=700x337 on=G05
2026-12-02 09:05:46 UTC  CROP  P15 P15_c02.jpg scan_box=227,1792,713,1952 size=700x230 on=G05
2026-12-02 09:05:46 UTC  CROP  P16 P16_c01.jpg scan_box=767,1572,1171,1748 size=700x305 on=G05
2026-12-02 09:05:47 UTC  CROP  P16 P16_c02.jpg scan_box=703,1797,1111,1973 size=700x302
2026-12-02 09:05:47 UTC  CROP  P17 P17_c01.jpg scan_box=404,1997,947,2100 size=700x133
2026-12-02 09:05:47 UTC  CROP  P18 P18_c01.jpg scan_box=1043,1945,1376,2041 size=700x202
2026-12-02 09:05:47 UTC  CROP  X01 X01_c01.jpg scan_box=900,1156,1045,1261 size=700x507 on=G03
2026-12-02 09:05:47 UTC  CROP  X02 X02_c01.jpg scan_box=1438,2033,1693,2110 size=700x211 on=G06
2026-12-02 09:07:26 UTC  READINGS  places=15 letters=29 seen_sha256=c832663216748c195056e99acf2079d6c11d0f5e846568a45d929e33817b2a98
2026-12-02 09:09:46 UTC  CROP  X03 X03_c01.jpg scan_box=358,1489,543,1583 size=700x356 on=G05
2026-12-02 09:11:54 UTC  APPLY  places=15 changed=9 page_sha256=7412c06ecf11104c53aa6ba5ec43f8388d38993fdb18eea6a1cd0c75bbba17e7 answers_sha256=cafc3d3ef1b1e90816a8c9d55f575b785c3d7c8a1bcde2832617ead006e226c1 unknown_commands=0
2026-12-02 09:11:54 UTC  DONE  all conditions hold
2026-12-02 09:13:40 UTC  APPLY  places=15 changed=9 page_sha256=7412c06ecf11104c53aa6ba5ec43f8388d38993fdb18eea6a1cd0c75bbba17e7 answers_sha256=98609c0f10433921fd5c20e4b7f5f2e44e0c050c34ebb55477f014e1fd67d302 unknown_commands=0
2026-12-02 09:13:40 UTC  DONE  all conditions hold
2026-12-02 09:14:19 UTC  DONE  all conditions hold
```
