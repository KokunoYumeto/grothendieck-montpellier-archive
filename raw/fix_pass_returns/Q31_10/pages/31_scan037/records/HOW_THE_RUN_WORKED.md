# How the run worked: Q31_10_31_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_10_31_037

Page: cote 31, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 13:35:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:18:27 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=27
2026-12-02 13:19:49 UTC  CROP  P01 P01_c01.jpg scan_box=684,507,864,597 size=700x350
2026-12-02 13:19:49 UTC  CROP  P02 P02_c01.jpg scan_box=1305,414,1641,486 size=700x150
2026-12-02 13:19:49 UTC  CROP  P04 P04_c01.jpg scan_box=348,621,419,697 size=654x700
2026-12-02 13:19:49 UTC  CROP  P07 P07_c01.jpg scan_box=289,699,362,773 size=691x700
2026-12-02 13:19:49 UTC  CROP  P12 P12_c01.jpg scan_box=1353,727,1636,864 size=700x339
2026-12-02 13:19:50 UTC  CROP  P14 P14_c01.jpg scan_box=693,861,1319,961 size=700x112 on=G01
2026-12-02 13:19:50 UTC  CROP  P15 P15_c01.jpg scan_box=271,961,694,1075 size=700x189 on=G01
2026-12-02 13:19:50 UTC  CROP  P15 P15_c02.jpg scan_box=688,960,1107,1061 size=700x169 on=G01
2026-12-02 13:19:50 UTC  CROP  P15 P15_c03.jpg scan_box=1215,944,1655,1049 size=700x167 on=G01
2026-12-02 13:19:50 UTC  CROP  P19 P19_c01.jpg scan_box=287,1344,525,1440 size=700x282
2026-12-02 13:19:51 UTC  CROP  P22 P22_c01.jpg scan_box=1191,1347,1333,1428 size=700x399
2026-12-02 13:19:51 UTC  CROP  P23 P23_c01.jpg scan_box=1142,1432,1278,1509 size=700x396
2026-12-02 13:19:51 UTC  CROP  P24 P24_c01.jpg scan_box=761,1531,1004,1604 size=700x210
2026-12-02 13:19:51 UTC  CROP  P25 P25_c01.jpg scan_box=944,1575,1024,1650 size=700x656
2026-12-02 13:21:38 UTC  READINGS  places=12 letters=23 seen_sha256=d8c27fffc06b071054a60e5311a56dd3a25489dee5fcd285ffea6404a509ef80
2026-12-02 13:24:41 UTC  APPLY  places=12 changed=3 page_sha256=78f6fb47c7dc868c570ed89f6a16910131a3602a79069f230e235ca27995cf26 answers_sha256=fe24ea7bd4455ebdfa68c218b7432cb8a4ac642043ee0823c017f85194bf0fcb unknown_commands=0
2026-12-02 13:24:41 UTC  DONE  all conditions hold
2026-12-02 13:33:33 UTC  APPLY  places=12 changed=3 page_sha256=78f6fb47c7dc868c570ed89f6a16910131a3602a79069f230e235ca27995cf26 answers_sha256=72add264bc78ac8c10262fca44d509e92a0b24faeeb094611cdb44c46fa8ce6a unknown_commands=0
2026-12-02 13:33:33 UTC  DONE  all conditions hold
2026-12-02 13:34:32 UTC  DONE  all conditions hold
2026-12-02 13:35:00 UTC  DONE  all conditions hold
```
