# How the run worked: Q93_12_93_206

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_12_93_206

Page: cote 93, scan 206. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:00:02 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=30
2026-12-02 09:01:58 UTC  CROP  P01 P01_c01.jpg scan_box=1266,70,1368,169 size=700x679
2026-12-02 09:01:59 UTC  CROP  P02 P02_c01.jpg scan_box=305,234,512,315 size=700x274
2026-12-02 09:01:59 UTC  CROP  P02 P02_c02.jpg scan_box=654,229,944,311 size=700x198
2026-12-02 09:01:59 UTC  CROP  P03 P03_c01.jpg scan_box=250,340,461,409 size=700x229
2026-12-02 09:01:59 UTC  CROP  P03 P03_c02.jpg scan_box=1014,175,1653,297 size=700x134
2026-12-02 09:01:59 UTC  CROP  P06 P06_c01.jpg scan_box=1352,361,1513,431 size=700x304
2026-12-02 09:02:00 UTC  CROP  P07 P07_c01.jpg scan_box=316,475,628,616 size=700x316
2026-12-02 09:02:00 UTC  CROP  P07 P07_c02.jpg scan_box=692,460,999,563 size=700x235
2026-12-02 09:02:00 UTC  CROP  P07 P07_c03.jpg scan_box=1073,434,1389,543 size=700x241
2026-12-02 09:02:00 UTC  CROP  P08 P08_c01.jpg scan_box=385,567,737,686 size=700x237
2026-12-02 09:02:00 UTC  CROP  P11 P11_c01.jpg scan_box=1239,708,1574,796 size=700x184
2026-12-02 09:02:01 UTC  CROP  P11 P11_c02.jpg scan_box=1243,712,1620,803 size=700x169 on=G02
2026-12-02 09:02:01 UTC  CROP  P12 P12_c01.jpg scan_box=1133,798,1399,900 size=700x268
2026-12-02 09:02:01 UTC  CROP  P14 P14_c01.jpg scan_box=803,910,944,987 size=700x382
2026-12-02 09:02:01 UTC  CROP  P15 P15_c01.jpg scan_box=364,1012,643,1106 size=700x236
2026-12-02 09:02:01 UTC  CROP  P15 P15_c02.jpg scan_box=726,1008,1112,1107 size=700x180
2026-12-02 09:02:01 UTC  CROP  P17 P17_c01.jpg scan_box=1460,1084,1546,1137 size=700x431 on=G04
2026-12-02 09:02:02 UTC  CROP  P18 P18_c01.jpg scan_box=427,1204,556,1275 size=700x385
2026-12-02 09:02:02 UTC  CROP  P19 P19_c01.jpg scan_box=946,1156,1235,1251 size=700x230
2026-12-02 09:02:02 UTC  CROP  P21 P21_c01.jpg scan_box=238,1481,330,1555 size=700x563
2026-12-02 09:02:02 UTC  CROP  P21 P21_c02.jpg scan_box=403,1450,763,1546 size=700x187
2026-12-02 09:02:02 UTC  CROP  P21 P21_c03.jpg scan_box=763,1431,1158,1605 size=700x308
2026-12-02 09:02:02 UTC  CROP  P22 P22_c01.jpg scan_box=436,1625,511,1681 size=700x523
2026-12-02 09:02:03 UTC  CROP  P23 P23_c01.jpg scan_box=621,1608,959,1684 size=700x157
2026-12-02 09:02:03 UTC  CROP  P24 P24_c01.jpg scan_box=991,1607,1108,1678 size=700x425
2026-12-02 09:02:03 UTC  CROP  P25 P25_c01.jpg scan_box=1129,1597,1218,1660 size=700x496
2026-12-02 09:02:03 UTC  CROP  P28 P28_c01.jpg scan_box=755,1904,929,1976 size=700x290
2026-12-02 09:02:03 UTC  CROP  P31 P31_c01.jpg scan_box=18,575,304,799 size=700x548 on=G03
2026-12-02 09:02:03 UTC  CROP  P32 P32_c01.jpg scan_box=18,768,252,1051 size=579x700 on=G03
2026-12-02 09:03:30 UTC  READINGS  places=21 letters=41 seen_sha256=bc2f5a2f413709695b5b99779661816e514a9bbb677cc2ed333cf4c2989a70c5
2026-12-02 09:05:05 UTC  CROP  P15 P15_c03.jpg scan_box=233,1029,312,1100 size=700x629 on=G04
2026-12-02 09:05:05 UTC  CROP  P11 P11_c03.jpg scan_box=1439,712,1580,800 size=700x437 on=G02
2026-12-02 09:07:12 UTC  APPLY  places=21 changed=9 page_sha256=f3f6e7e7499e435bb63d8f678a89b57db8342d5f7076b809470b403ed4afa8d6 answers_sha256=5d9d73d4fe53e7523b5fd451437d2c233100cbfb4f2b5fda6c24c470355b872b unknown_commands=0
2026-12-02 09:07:12 UTC  DONE  all conditions hold
2026-12-02 09:34:20 UTC  DONE  all conditions hold
```
