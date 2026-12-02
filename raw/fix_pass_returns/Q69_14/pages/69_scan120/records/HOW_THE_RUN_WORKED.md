# How the run worked: Q69_14_69_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_14_69_120

Page: cote 69, scan 120. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:01 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=10
2026-12-02 12:41:09 UTC  CROP  P01 P01_c01.jpg scan_box=838,1934,1334,2179 size=700x346 on=page.jpg
2026-12-02 12:41:09 UTC  CROP  P01 P01_c02.jpg scan_box=243,1949,817,2190 size=700x294 on=page.jpg
2026-12-02 12:41:09 UTC  CROP  P02 P02_c01.jpg scan_box=827,1931,1063,2018 size=700x258 on=G04
2026-12-02 12:41:09 UTC  CROP  P03 P03_c01.jpg scan_box=997,1775,1271,1888 size=700x289 on=G04
2026-12-02 12:41:09 UTC  CROP  P03 P03_c02.jpg scan_box=727,1681,1248,1762 size=700x109 on=G04
2026-12-02 12:41:10 UTC  CROP  P04 P04_c01.jpg scan_box=283,1605,511,1909 size=525x700 on=G04
2026-12-02 12:41:10 UTC  CROP  P04 P04_c02.jpg scan_box=614,1576,815,1882 size=460x700 on=G04
2026-12-02 12:41:10 UTC  CROP  P05 P05_c01.jpg scan_box=952,1594,1235,1675 size=700x200 on=G04
2026-12-02 12:41:10 UTC  CROP  P06 P06_c01.jpg scan_box=990,1111,1338,1335 size=700x451 on=G04
2026-12-02 12:41:10 UTC  CROP  P07 P07_c01.jpg scan_box=1169,1251,1287,1382 size=631x700 on=G04
2026-12-02 12:41:11 UTC  CROP  P08 P08_c01.jpg scan_box=1045,1333,1167,1441 size=700x620 on=G04
2026-12-02 12:41:11 UTC  CROP  P09 P09_c01.jpg scan_box=1004,1331,1085,1411 size=700x691 on=G04
2026-12-02 12:41:11 UTC  CROP  P10 P10_c01.jpg scan_box=969,1170,1086,1289 size=688x700 on=G04
2026-12-02 12:41:11 UTC  CROP  P11 P11_c01.jpg scan_box=652,1315,958,1421 size=700x242 on=G04
2026-12-02 12:41:11 UTC  CROP  P11 P11_c02.jpg scan_box=256,1460,504,1537 size=700x217 on=G04
2026-12-02 12:41:12 UTC  CROP  P12 P12_c01.jpg scan_box=214,1277,580,1499 size=700x425 on=page.jpg
2026-12-02 12:41:12 UTC  CROP  P13 P13_c01.jpg scan_box=156,1159,441,1303 size=700x354 on=G03
2026-12-02 12:41:12 UTC  CROP  P14 P14_c01.jpg scan_box=526,1094,853,1182 size=700x188 on=G03
2026-12-02 12:41:12 UTC  CROP  P15 P15_c01.jpg scan_box=294,1018,561,1094 size=700x199 on=G03
2026-12-02 12:41:12 UTC  CROP  P16 P16_c01.jpg scan_box=755,912,914,982 size=700x308 on=G02
2026-12-02 12:41:12 UTC  CROP  P17 P17_c01.jpg scan_box=821,835,912,912 size=700x592 on=G02
2026-12-02 12:41:13 UTC  CROP  P18 P18_c01.jpg scan_box=638,840,807,913 size=700x302 on=G02
2026-12-02 12:41:13 UTC  CROP  P19 P19_c01.jpg scan_box=736,778,852,840 size=700x374 on=G02
2026-12-02 12:41:13 UTC  CROP  P20 P20_c01.jpg scan_box=206,443,573,576 size=700x254 on=page.jpg
2026-12-02 12:44:27 UTC  CROP  P13 P13_c02.jpg scan_box=547,1208,798,1280 size=700x201 on=G03
2026-12-02 12:44:27 UTC  CROP  P16 P16_c02.jpg scan_box=949,705,1367,1071 size=700x613 on=page.jpg
2026-12-02 12:45:44 UTC  READINGS  places=20 letters=40 seen_sha256=77a67bbac7ecf0e7dcb51b0afaa99a353cbdd73ac836233153becee7d41f0381
2026-12-02 12:48:01 UTC  CROP  P04 P04_c03.jpg scan_box=384,1855,508,1907 size=700x294 on=G04
2026-12-02 12:55:57 UTC  APPLY  places=20 changed=15 page_sha256=b2f3078b00c27ffc046363ab565ad251adaa6990c65222ac05bd74ae5fbbddb8 answers_sha256=941cbe885fdf851aeef82704db588b09dbf8c827ce8f3cbc96f72d05048186aa unknown_commands=0
2026-12-02 12:55:57 UTC  DONE  all conditions hold
2026-12-02 12:58:29 UTC  DONE  all conditions hold
```
