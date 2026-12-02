# How the run worked: Q18_04_18_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_04_18_013

Page: cote 18, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:10:04 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=16
2026-12-02 12:11:10 UTC  CROP  P01 P01_c01.jpg scan_box=1106,36,1202,122 size=700x627
2026-12-02 12:11:10 UTC  CROP  P03 P03_c01.jpg scan_box=735,293,1021,377 size=700x206
2026-12-02 12:11:11 UTC  CROP  P06 P06_c01.jpg scan_box=1110,595,1252,687 size=700x454
2026-12-02 12:11:11 UTC  CROP  P07 P07_c01.jpg scan_box=1279,580,1442,662 size=700x352
2026-12-02 12:11:12 UTC  CROP  P08 P08_c01.jpg scan_box=709,773,834,845 size=700x403
2026-12-02 12:11:13 UTC  CROP  P09 P09_c01.jpg scan_box=1042,734,1540,820 size=700x121
2026-12-02 12:11:13 UTC  CROP  P10 P10_c01.jpg scan_box=514,840,732,929 size=700x286
2026-12-02 12:11:14 UTC  CROP  P11 P11_c01.jpg scan_box=297,886,550,984 size=700x271
2026-12-02 12:11:14 UTC  CROP  P12 P12_c01.jpg scan_box=575,908,1001,1019 size=700x182
2026-12-02 12:11:15 UTC  CROP  P12 P12_c02.jpg scan_box=1058,838,1320,930 size=700x246
2026-12-02 12:11:15 UTC  CROP  P13 P13_c01.jpg scan_box=253,1208,445,1315 size=700x390
2026-12-02 12:11:16 UTC  CROP  P14 P14_c01.jpg scan_box=1432,1121,1523,1203 size=700x631
2026-12-02 12:11:17 UTC  CROP  P15 P15_c01.jpg scan_box=272,1304,548,1409 size=700x266
2026-12-02 12:11:17 UTC  CROP  P17 P17_c01.jpg scan_box=32,1248,227,1423 size=700x628
2026-12-02 12:12:34 UTC  CROP  P04 P04_c01.jpg scan_box=336,404,498,465 size=700x264
2026-12-02 12:12:34 UTC  CROP  P10 P10_c02.jpg scan_box=240,841,569,938 size=700x206
2026-12-02 12:12:35 UTC  CROP  P12 P12_c03.jpg scan_box=964,885,1549,984 size=700x118
2026-12-02 12:12:35 UTC  CROP  P05 P05_c01.jpg scan_box=1157,362,1300,425 size=700x308
2026-12-02 12:13:25 UTC  READINGS  places=15 letters=30 seen_sha256=8c945be34dc16e7921bd453655f5c014a9da9a3616d1f71b1a00976c53965cee
2026-12-02 12:15:28 UTC  CROP  X01 X01_c01.jpg scan_box=1370,821,1575,919 size=700x335 on=G02
2026-12-02 12:16:14 UTC  CROP  X02 X02_c01.jpg scan_box=402,233,534,298 size=700x345 on=G01
2026-12-02 12:16:14 UTC  CROP  X03 X03_c01.jpg scan_box=739,268,836,322 size=700x390 on=G01
2026-12-02 12:16:15 UTC  CROP  X04 X04_c01.jpg scan_box=380,561,525,645 size=700x406 on=G02
2026-12-02 12:17:35 UTC  APPLY  places=15 changed=12 page_sha256=85d74d12a811bc058f483dc03aeb1eb4ba6fc15398d2c5a354be7833ac4458cf answers_sha256=b48f0e574150551835ef4057f82dc40cb8d5c7e99df2ef82a645e1e22396daa8 unknown_commands=0
2026-12-02 12:17:35 UTC  DONE  all conditions hold
2026-12-02 12:48:19 UTC  DONE  all conditions hold
```
