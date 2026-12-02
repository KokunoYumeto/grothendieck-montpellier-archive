# How the run worked: Q93_06_93_172

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_06_93_172

Page: cote 93, scan 172. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:06:01 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=30
2026-12-02 12:07:32 UTC  CROP  P01 P01_c01.jpg scan_box=735,156,1142,248 size=700x158
2026-12-02 12:07:32 UTC  CROP  P03 P03_c01.jpg scan_box=712,315,788,374 size=700x543
2026-12-02 12:07:32 UTC  CROP  P06 P06_c01.jpg scan_box=782,369,1057,446 size=700x196
2026-12-02 12:07:33 UTC  CROP  P07 P07_c01.jpg scan_box=1094,368,1345,573 size=700x572
2026-12-02 12:07:33 UTC  CROP  P07 P07_c02.jpg scan_box=1315,384,1566,562 size=700x496
2026-12-02 12:07:33 UTC  CROP  P08 P08_c01.jpg scan_box=399,525,590,615 size=700x330
2026-12-02 12:07:33 UTC  CROP  P08 P08_c02.jpg scan_box=637,522,874,598 size=700x224
2026-12-02 12:07:33 UTC  CROP  P13 P13_c01.jpg scan_box=727,1038,1033,1153 size=700x263
2026-12-02 12:07:33 UTC  CROP  P13 P13_c02.jpg scan_box=1043,1023,1472,1133 size=700x179
2026-12-02 12:07:34 UTC  CROP  P13 P13_c03.jpg scan_box=721,1137,1033,1217 size=700x179
2026-12-02 12:07:34 UTC  CROP  P14 P14_c01.jpg scan_box=689,1360,1016,1444 size=700x180
2026-12-02 12:07:34 UTC  CROP  P15 P15_c01.jpg scan_box=1012,1346,1465,1428 size=700x127
2026-12-02 12:07:34 UTC  CROP  P16 P16_c01.jpg scan_box=789,1410,1304,1527 size=700x159
2026-12-02 12:07:34 UTC  CROP  P17 P17_c01.jpg scan_box=1369,1407,1628,1495 size=700x238
2026-12-02 12:07:34 UTC  CROP  P18 P18_c01.jpg scan_box=492,1496,705,1596 size=700x329
2026-12-02 12:07:35 UTC  CROP  P24 P24_c01.jpg scan_box=1382,1633,1622,1698 size=700x190
2026-12-02 12:07:35 UTC  CROP  P25 P25_c01.jpg scan_box=528,1721,896,1826 size=700x200
2026-12-02 12:07:35 UTC  CROP  P26 P26_c01.jpg scan_box=953,1716,1092,1787 size=700x358 on=G04
2026-12-02 12:07:35 UTC  CROP  P27 P27_c01.jpg scan_box=550,1892,885,1980 size=700x184
2026-12-02 12:07:35 UTC  CROP  P27 P27_c02.jpg scan_box=909,1880,1083,1976 size=700x386
2026-12-02 12:07:35 UTC  CROP  P28 P28_c01.jpg scan_box=413,1969,553,2048 size=700x395
2026-12-02 12:07:36 UTC  CROP  P30 P30_c01.jpg scan_box=594,2013,1017,2096 size=700x137
2026-12-02 12:09:19 UTC  READINGS  places=17 letters=34 seen_sha256=cee9c8bb9e49d6913cfd715c1c33730cecbb771487c5cb8c107914ab29c7f053
2026-12-02 12:09:56 UTC  CROP  P07 P07_c03.jpg scan_box=1107,481,1383,596 size=700x292
2026-12-02 12:17:00 UTC  APPLY  places=17 changed=6 page_sha256=25be99fa8c0d795f418e8b269e4b5fa7d66dd62fed02788fa88c3598aacf1893 answers_sha256=4ba0b98e635b24403310b47c3c755cae39645ace408be54160a3fd855b603fb9 unknown_commands=0
2026-12-02 12:17:00 UTC  DONE  all conditions hold
2026-12-02 12:19:41 UTC  DONE  all conditions hold
2026-12-02 12:20:50 UTC  DONE  all conditions hold
```
