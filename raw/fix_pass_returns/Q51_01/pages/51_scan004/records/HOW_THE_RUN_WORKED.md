# How the run worked: Q51_01_51_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_01_51_004

Page: cote 51, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 11:56:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:29:29 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=29
2026-12-02 11:30:20 UTC  CROP  P02 P02_c01.jpg scan_box=1021,105,1164,201 size=700x470
2026-12-02 11:30:20 UTC  CROP  P04 P04_c01.jpg scan_box=1474,236,1658,310 size=700x282
2026-12-02 11:30:20 UTC  CROP  P06 P06_c01.jpg scan_box=1321,503,1539,576 size=700x234
2026-12-02 11:30:20 UTC  CROP  P07 P07_c01.jpg scan_box=822,581,1056,655 size=700x221
2026-12-02 11:30:21 UTC  CROP  P08 P08_c01.jpg scan_box=1072,571,1156,655 size=700x700
2026-12-02 11:30:21 UTC  CROP  P09 P09_c01.jpg scan_box=1209,579,1470,649 size=700x188
2026-12-02 11:30:21 UTC  CROP  P10 P10_c01.jpg scan_box=358,759,610,880 size=700x336
2026-12-02 11:30:21 UTC  CROP  P11 P11_c01.jpg scan_box=891,793,986,859 size=700x486
2026-12-02 11:30:21 UTC  CROP  P14 P14_c01.jpg scan_box=371,977,622,1040 size=700x176
2026-12-02 11:30:22 UTC  CROP  P15 P15_c01.jpg scan_box=1082,963,1165,1038 size=700x633
2026-12-02 11:30:22 UTC  CROP  P16 P16_c01.jpg scan_box=1222,951,1295,1033 size=623x700
2026-12-02 11:30:22 UTC  CROP  P18 P18_c01.jpg scan_box=1158,1231,1360,1306 size=700x260
2026-12-02 11:30:22 UTC  CROP  P21 P21_c01.jpg scan_box=1431,1315,1571,1374 size=700x295
2026-12-02 11:30:22 UTC  CROP  P22 P22_c01.jpg scan_box=879,1429,953,1505 size=682x700
2026-12-02 11:30:22 UTC  CROP  P23 P23_c01.jpg scan_box=994,1382,1330,1439 size=700x119
2026-12-02 11:30:23 UTC  CROP  P24 P24_c01.jpg scan_box=914,1492,1091,1567 size=700x297
2026-12-02 11:30:23 UTC  CROP  P26 P26_c01.jpg scan_box=1343,1474,1530,1571 size=700x363
2026-12-02 11:30:23 UTC  CROP  P28 P28_c01.jpg scan_box=685,1819,799,1883 size=700x393
2026-12-02 11:31:09 UTC  READINGS  places=18 letters=34 seen_sha256=5e687937881842b8b0dc9e247f0f2f1ac99ea0c35c5111360254dd778160a2ca
2026-12-02 11:32:33 UTC  CROP  X01 X01_c01.jpg scan_box=308,100,470,169 size=700x298 on=G01
2026-12-02 11:32:33 UTC  CROP  X02 X02_c01.jpg scan_box=517,687,590,755 size=700x652 on=G02
2026-12-02 11:33:36 UTC  APPLY  places=18 changed=11 page_sha256=0a20c44183564b2da8dd12fc82ee950dac1390c48fe47c5fba62cc12c049cd37 answers_sha256=f4b0a13329da0550eddde92184d039eb7757cb3e31e73d21b9d1c82077cdd78a unknown_commands=0
2026-12-02 11:33:36 UTC  DONE  all conditions hold
2026-12-02 11:56:22 UTC  DONE  all conditions hold
```
