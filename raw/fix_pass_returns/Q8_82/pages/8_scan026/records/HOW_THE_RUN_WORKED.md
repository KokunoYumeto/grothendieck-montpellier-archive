# How the run worked: Q8_82_8_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_82_8_026

Page: cote 8, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:52 UTC.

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
| a letter | 7 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:13 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=23
2026-12-02 09:09:45 UTC  CROP  P02 P02_c01.jpg scan_box=1290,168,1625,254 size=700x180
2026-12-02 09:09:45 UTC  CROP  P03 P03_c01.jpg scan_box=1068,243,1265,323 size=700x284
2026-12-02 09:09:45 UTC  CROP  P04 P04_c01.jpg scan_box=375,323,497,388 size=700x373
2026-12-02 09:09:45 UTC  CROP  P05 P05_c01.jpg scan_box=702,387,973,483 size=700x248
2026-12-02 09:09:46 UTC  CROP  P06 P06_c01.jpg scan_box=733,490,935,574 size=700x291
2026-12-02 09:09:46 UTC  CROP  P07 P07_c01.jpg scan_box=1031,487,1159,564 size=700x421
2026-12-02 09:09:46 UTC  CROP  P10 P10_c01.jpg scan_box=638,713,752,782 size=700x424
2026-12-02 09:09:46 UTC  CROP  P11 P11_c01.jpg scan_box=687,1011,923,1155 size=700x427
2026-12-02 09:09:46 UTC  CROP  P12 P12_c01.jpg scan_box=282,1155,881,1229 size=700x86
2026-12-02 09:09:46 UTC  CROP  P13 P13_c01.jpg scan_box=645,1159,900,1250 size=700x250 on=G04
2026-12-02 09:09:47 UTC  CROP  P14 P14_c01.jpg scan_box=697,1243,823,1347 size=700x578
2026-12-02 09:09:47 UTC  CROP  P16 P16_c01.jpg scan_box=541,1434,838,1550 size=700x273
2026-12-02 09:09:47 UTC  CROP  P17 P17_c01.jpg scan_box=292,1741,361,1786 size=700x457
2026-12-02 09:09:47 UTC  CROP  P18 P18_c01.jpg scan_box=292,1741,361,1786 size=700x457
2026-12-02 09:09:47 UTC  CROP  P19 P19_c01.jpg scan_box=767,1724,1148,1812 size=700x162
2026-12-02 09:09:47 UTC  CROP  P20 P20_c01.jpg scan_box=898,1848,1036,1914 size=700x335
2026-12-02 09:09:48 UTC  CROP  P22 P22_c01.jpg scan_box=524,1964,906,2061 size=700x178
2026-12-02 09:09:48 UTC  CROP  P24 P24_c01.jpg scan_box=23,327,262,511 size=700x539
2026-12-02 09:09:48 UTC  CROP  P24 P24_c02.jpg scan_box=26,485,278,707 size=700x617
2026-12-02 09:09:48 UTC  CROP  P26 P26_c01.jpg scan_box=1326,1522,1664,1722 size=700x414 on=G05
2026-12-02 09:11:21 UTC  READINGS  places=19 letters=35 seen_sha256=35b9e013216995599a0e38ccbe11d358cae5c214e999b053797bd8ce87f90319
2026-12-02 09:12:09 UTC  CROP  P17 P17_c02.jpg scan_box=1224,1645,1306,1707 size=700x529
2026-12-02 09:12:09 UTC  CROP  P19 P19_c02.jpg scan_box=822,1750,887,1812 size=700x668
2026-12-02 09:12:09 UTC  CROP  P22 P22_c02.jpg scan_box=1260,1932,1467,2010 size=700x264
2026-12-02 09:12:10 UTC  CROP  P24 P24_c03.jpg scan_box=22,235,257,373 size=700x411
2026-12-02 09:12:10 UTC  CROP  P26 P26_c02.jpg scan_box=1522,1647,1675,1740 size=700x425 on=G05
2026-12-02 09:14:37 UTC  APPLY  places=19 changed=9 page_sha256=7d6a164951b9f1ebf8c35ca0c54fe495b6febc510ccf708b36182a0b3a8d1b1b answers_sha256=6f8fb673aa73e5ebf445c5a6eda23ae08f6cc5754e01b917b4c1687bb0b55956 unknown_commands=0
2026-12-02 09:14:37 UTC  DONE  all conditions hold
2026-12-02 09:51:52 UTC  DONE  all conditions hold
```
