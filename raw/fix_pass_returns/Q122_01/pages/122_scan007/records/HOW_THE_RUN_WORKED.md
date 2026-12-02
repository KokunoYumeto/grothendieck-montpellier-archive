# How the run worked: Q122_01_122_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_01_122_007

Page: cote 122, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 13:39:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:08:26 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=13
2026-12-02 13:10:00 UTC  CROP  P01 P01_c01.jpg scan_box=553,110,633,169 size=700x516
2026-12-02 13:10:00 UTC  CROP  P04 P04_c01.jpg scan_box=353,398,432,469 size=700x629
2026-12-02 13:10:01 UTC  CROP  P05 P05_c01.jpg scan_box=907,459,1161,536 size=700x212
2026-12-02 13:10:01 UTC  CROP  P06 P06_c01.jpg scan_box=1339,532,1476,593 size=700x312
2026-12-02 13:10:01 UTC  CROP  P07 P07_c01.jpg scan_box=972,651,1221,717 size=700x186
2026-12-02 13:10:01 UTC  CROP  P08 P08_c01.jpg scan_box=834,771,1200,829 size=700x111 on=G02
2026-12-02 13:10:01 UTC  CROP  P09 P09_c01.jpg scan_box=1237,1010,1511,1095 size=700x217
2026-12-02 13:10:02 UTC  CROP  P09 P09_c02.jpg scan_box=1540,1019,1677,1085 size=700x337
2026-12-02 13:10:02 UTC  CROP  P10 P10_c01.jpg scan_box=1458,1352,1551,1412 size=700x452
2026-12-02 13:10:02 UTC  CROP  P11 P11_c01.jpg scan_box=304,1428,449,1503 size=700x362
2026-12-02 13:10:02 UTC  CROP  P12 P12_c01.jpg scan_box=673,1425,1229,1506 size=700x102
2026-12-02 13:10:02 UTC  CROP  P13 P13_c01.jpg scan_box=330,1530,512,1613 size=700x319
2026-12-02 13:10:03 UTC  CROP  P13 P13_c02.jpg scan_box=331,1613,593,1697 size=700x224
2026-12-02 13:10:03 UTC  CROP  P13 P13_c03.jpg scan_box=353,1716,842,1790 size=700x106
2026-12-02 13:10:03 UTC  CROP  P13 P13_c04.jpg scan_box=351,1813,877,1888 size=700x100
2026-12-02 13:10:03 UTC  CROP  P14 P14_c01.jpg scan_box=159,865,516,1150 size=700x559 on=G03
2026-12-02 13:10:03 UTC  CROP  P15 P15_c01.jpg scan_box=1404,1075,1597,1283 size=650x700 on=G03
2026-12-02 13:10:03 UTC  CROP  X01 X01_c01.jpg scan_box=422,247,649,314 size=700x207 on=G01
2026-12-02 13:11:51 UTC  CROP  P12 P12_c02.jpg scan_box=884,1427,976,1491 size=700x487
2026-12-02 13:12:29 UTC  READINGS  places=13 letters=25 seen_sha256=bff1d9ab051b5edc8149be9e217d6ba1cac0f3698469e086448913d57e734574
2026-12-02 13:16:31 UTC  APPLY  places=13 changed=9 page_sha256=68e78c79a4b97777f75c1dde040210885bde99e4bc15460bc52c6cda0d2172e8 answers_sha256=51a86b302553a661afbdceecf874eb64ccd5901aa4b5ceaa947b594ffe020b30 unknown_commands=0
2026-12-02 13:16:31 UTC  DONE  all conditions hold
2026-12-02 13:37:01 UTC  DONE  all conditions hold
2026-12-02 13:39:36 UTC  DONE  all conditions hold
```
