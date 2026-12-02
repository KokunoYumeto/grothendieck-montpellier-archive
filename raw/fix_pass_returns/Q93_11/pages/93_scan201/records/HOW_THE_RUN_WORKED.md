# How the run worked: Q93_11_93_201

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_11_93_201

Page: cote 93, scan 201. Written by tools/done.py from out/progress.log, 2026-12-02 19:49:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:37:51 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=23
2026-12-02 19:40:03 UTC  CROP  P01 P01_c01.jpg scan_box=650,140,956,227 size=700x199
2026-12-02 19:40:03 UTC  CROP  P02 P02_c01.jpg scan_box=423,243,728,343 size=700x230 on=page.jpg
2026-12-02 19:40:04 UTC  CROP  P03 P03_c01.jpg scan_box=846,289,1186,423 size=700x276 on=page.jpg
2026-12-02 19:40:04 UTC  CROP  P04 P04_c01.jpg scan_box=647,512,866,637 size=700x400
2026-12-02 19:40:04 UTC  CROP  P04 P04_c02.jpg scan_box=901,513,1006,635 size=602x700
2026-12-02 19:40:05 UTC  CROP  P05 P05_c01.jpg scan_box=1211,636,1377,709 size=700x308
2026-12-02 19:40:05 UTC  CROP  P06 P06_c01.jpg scan_box=689,719,1024,896 size=700x370
2026-12-02 19:40:06 UTC  CROP  P07 P07_c01.jpg scan_box=315,1014,488,1126 size=700x453
2026-12-02 19:40:06 UTC  CROP  P09 P09_c01.jpg scan_box=1109,941,1215,1039 size=700x647
2026-12-02 19:40:06 UTC  CROP  P09 P09_c02.jpg scan_box=941,973,1121,1076 size=700x401
2026-12-02 19:40:07 UTC  CROP  P13 P13_c01.jpg scan_box=1030,1231,1140,1304 size=700x465
2026-12-02 19:40:07 UTC  CROP  P14 P14_c01.jpg scan_box=703,1320,1034,1424 size=700x220
2026-12-02 19:40:07 UTC  CROP  P15 P15_c01.jpg scan_box=539,1426,753,1515 size=700x291
2026-12-02 19:40:08 UTC  CROP  P16 P16_c01.jpg scan_box=837,1528,951,1607 size=700x485
2026-12-02 19:40:08 UTC  CROP  P17 P17_c01.jpg scan_box=1135,1474,1258,1584 size=700x626
2026-12-02 19:40:09 UTC  CROP  P19 P19_c01.jpg scan_box=1033,1612,1225,1694 size=700x299
2026-12-02 19:40:09 UTC  CROP  P21 P21_c01.jpg scan_box=1376,1703,1484,1794 size=700x590
2026-12-02 19:40:09 UTC  CROP  P22 P22_c01.jpg scan_box=660,1890,966,1995 size=700x240
2026-12-02 19:40:10 UTC  CROP  P22 P22_c02.jpg scan_box=819,1942,1178,2129 size=700x365 on=page.jpg
2026-12-02 19:42:41 UTC  READINGS  places=15 letters=29 seen_sha256=5c589f1752310b9cda55d56fb02bed9c591311dfae14d7a017469353ec4f3d1e
2026-12-02 19:44:52 UTC  CROP  P04 P04_c03.jpg scan_box=1066,503,1329,624 size=700x322
2026-12-02 19:46:41 UTC  APPLY  places=15 changed=6 page_sha256=46e9bfe20dfc9e5daa3874025d327d72acb1054324ea4b51583667c9c39a4b77 answers_sha256=587e35723efc4d1c4b11520daa5faee215310127c3450cdb0f7ebae0c299d577 unknown_commands=0
2026-12-02 19:46:41 UTC  DONE  all conditions hold
2026-12-02 19:49:32 UTC  DONE  all conditions hold
```
