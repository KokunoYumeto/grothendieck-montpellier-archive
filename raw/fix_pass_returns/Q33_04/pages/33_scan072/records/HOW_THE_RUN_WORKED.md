# How the run worked: Q33_04_33_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_04_33_072

Page: cote 33, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:57 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-02 11:55:41 UTC  CROP  P01 P01_c01.jpg scan_box=1089,50,1582,154 size=700x148
2026-12-02 11:55:41 UTC  CROP  P03 P03_c01.jpg scan_box=1036,151,1333,264 size=700x266
2026-12-02 11:55:42 UTC  CROP  P04 P04_c01.jpg scan_box=755,350,1223,428 size=700x117
2026-12-02 11:55:42 UTC  CROP  P06 P06_c01.jpg scan_box=1344,431,1538,502 size=700x256
2026-12-02 11:55:42 UTC  CROP  P07 P07_c01.jpg scan_box=1379,480,1623,581 size=700x290
2026-12-02 11:55:42 UTC  CROP  P07 P07_c02.jpg scan_box=197,509,779,647 size=700x166
2026-12-02 11:55:42 UTC  CROP  P07 P07_c03.jpg scan_box=763,510,1365,604 size=700x109
2026-12-02 11:55:42 UTC  CROP  P08 P08_c01.jpg scan_box=1142,551,1695,641 size=700x114
2026-12-02 11:55:43 UTC  CROP  P09 P09_c01.jpg scan_box=699,759,824,893 size=653x700
2026-12-02 11:55:43 UTC  CROP  P10 P10_c01.jpg scan_box=821,974,976,1082 size=700x488
2026-12-02 11:55:43 UTC  CROP  P11 P11_c01.jpg scan_box=775,1269,1324,1403 size=700x171
2026-12-02 11:55:43 UTC  CROP  P13 P13_c01.jpg scan_box=1587,1241,1697,1381 size=550x700
2026-12-02 11:55:43 UTC  CROP  P14 P14_c01.jpg scan_box=426,1545,856,1710 size=700x269
2026-12-02 11:55:43 UTC  CROP  P14 P14_c02.jpg scan_box=843,1558,1194,1696 size=700x275
2026-12-02 11:55:44 UTC  CROP  P15 P15_c01.jpg scan_box=1205,1730,1693,1872 size=700x204
2026-12-02 11:55:44 UTC  CROP  P17 P17_c01.jpg scan_box=722,1901,969,1997 size=700x272
2026-12-02 11:57:25 UTC  CROP  P07 P07_c04.jpg scan_box=197,517,350,586 size=700x316
2026-12-02 11:58:23 UTC  READINGS  places=14 letters=28 seen_sha256=cd46bdb760f996ca2118b2b50e49150801309020d6fa49e73bdae2b97cf8da83
2026-12-02 12:02:54 UTC  APPLY  places=14 changed=5 page_sha256=5470332ddc29ff11dee603f033d9a4a8b98650e1741ebc379ae23cf03bdcdff4 answers_sha256=fdb81abe883bef0f3da035364138c70be29cd084744bbdd0295a0fa517282abc unknown_commands=0
2026-12-02 12:02:54 UTC  DONE-NOT-YET  1 missing
2026-12-02 12:03:07 UTC  CROP  X01 X01_c01.jpg scan_box=1268,350,1514,424 size=700x211 on=G02
2026-12-02 12:03:52 UTC  APPLY  places=14 changed=5 page_sha256=5470332ddc29ff11dee603f033d9a4a8b98650e1741ebc379ae23cf03bdcdff4 answers_sha256=fdb81abe883bef0f3da035364138c70be29cd084744bbdd0295a0fa517282abc unknown_commands=0
2026-12-02 12:03:52 UTC  DONE  all conditions hold
2026-12-02 12:10:42 UTC  DONE  all conditions hold
```
