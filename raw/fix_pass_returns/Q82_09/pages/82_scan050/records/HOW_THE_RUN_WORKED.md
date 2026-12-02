# How the run worked: Q82_09_82_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_09_82_050

Page: cote 82, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 12:42:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:32 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=29
2026-12-02 12:27:14 UTC  CROP  P01 P01_c01.jpg scan_box=1029,66,1277,147 size=700x229
2026-12-02 12:27:14 UTC  CROP  P02 P02_c01.jpg scan_box=1134,232,1301,304 size=700x302
2026-12-02 12:27:14 UTC  CROP  P03 P03_c01.jpg scan_box=1315,228,1529,307 size=700x258
2026-12-02 12:27:15 UTC  CROP  P04 P04_c01.jpg scan_box=1046,304,1209,380 size=700x326
2026-12-02 12:27:15 UTC  CROP  P05 P05_c01.jpg scan_box=384,374,707,473 size=700x215
2026-12-02 12:27:15 UTC  CROP  P05 P05_c02.jpg scan_box=772,374,1172,474 size=700x175
2026-12-02 12:27:15 UTC  CROP  P06 P06_c01.jpg scan_box=1329,417,1409,472 size=700x481
2026-12-02 12:27:16 UTC  CROP  P07 P07_c01.jpg scan_box=262,432,508,575 size=700x407
2026-12-02 12:27:16 UTC  CROP  P08 P08_c01.jpg scan_box=979,498,1193,567 size=700x226
2026-12-02 12:27:16 UTC  CROP  P09 P09_c01.jpg scan_box=656,540,895,652 size=700x328
2026-12-02 12:27:16 UTC  CROP  P09 P09_c02.jpg scan_box=1409,532,1677,632 size=700x261
2026-12-02 12:27:17 UTC  CROP  P10 P10_c01.jpg scan_box=606,739,954,829 size=700x181
2026-12-02 12:27:17 UTC  CROP  P11 P11_c01.jpg scan_box=776,864,862,932 size=700x553
2026-12-02 12:27:17 UTC  CROP  P12 P12_c01.jpg scan_box=391,948,616,1026 size=700x243
2026-12-02 12:27:17 UTC  CROP  P14 P14_c01.jpg scan_box=1241,900,1547,1021 size=700x277
2026-12-02 12:27:18 UTC  CROP  P16 P16_c01.jpg scan_box=628,1107,965,1180 size=700x152
2026-12-02 12:27:18 UTC  CROP  P18 P18_c01.jpg scan_box=584,1290,987,1378 size=700x153
2026-12-02 12:27:18 UTC  CROP  P19 P19_c01.jpg scan_box=414,1373,622,1446 size=700x246
2026-12-02 12:27:18 UTC  CROP  P20 P20_c01.jpg scan_box=610,1413,1023,1566 size=700x259
2026-12-02 12:27:19 UTC  CROP  P22 P22_c01.jpg scan_box=823,1714,930,1782 size=700x445
2026-12-02 12:27:19 UTC  CROP  P23 P23_c01.jpg scan_box=1308,1683,1437,1787 size=700x564
2026-12-02 12:27:19 UTC  CROP  P24 P24_c01.jpg scan_box=1508,1709,1598,1788 size=700x614
2026-12-02 12:27:19 UTC  CROP  P29 P29_c01.jpg scan_box=641,2270,977,2350 size=700x167
2026-12-02 12:27:20 UTC  CROP  P30 P30_c01.jpg scan_box=1101,2232,1683,2361 size=700x155
2026-12-02 12:28:52 UTC  READINGS  places=25 letters=50 seen_sha256=f841dc1fa2878ee18dd83fe6d610bf3d31f4e913dcdb683d0e5f528b120c3e47
2026-12-02 12:37:10 UTC  CROP  P23 P23_c02.jpg scan_box=885,998,1026,1097 size=700x491 on=G03
2026-12-02 12:37:10 UTC  CROP  P22 P22_c02.jpg scan_box=934,1688,1298,1807 size=700x229
2026-12-02 12:37:11 UTC  CROP  X01 X01_c01.jpg scan_box=1477,308,1579,384 size=700x522 on=G02
2026-12-02 12:37:11 UTC  CROP  X02 X02_c01.jpg scan_box=802,943,1092,1022 size=700x191 on=G03
2026-12-02 12:37:11 UTC  CROP  X03 X03_c01.jpg scan_box=579,1811,1006,1895 size=700x138 on=G05
2026-12-02 12:37:11 UTC  CROP  X04 X04_c01.jpg scan_box=395,2016,517,2107 size=700x522 on=G06
2026-12-02 12:37:11 UTC  CROP  X05 X05_c01.jpg scan_box=1003,2110,1164,2190 size=700x348 on=G06
2026-12-02 12:37:12 UTC  CROP  X06 X06_c01.jpg scan_box=295,2200,393,2278 size=700x557 on=G06
2026-12-02 12:37:12 UTC  CROP  X07 X07_c01.jpg scan_box=478,2198,571,2281 size=700x625 on=G06
2026-12-02 12:39:50 UTC  APPLY  places=25 changed=16 page_sha256=a825a43c10f6b83d8d8c9f4bc97a8e15d2bc6a8ba9bac32868f612eeb31e1e7d answers_sha256=a0c16dffd2b0ad0410d406d741ca9dc96de053dc05524413c5961b3199b62e08 unknown_commands=0
2026-12-02 12:39:50 UTC  DONE  all conditions hold
2026-12-02 12:42:28 UTC  DONE  all conditions hold
```
