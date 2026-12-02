# How the run worked: Q86_03_86_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_03_86_015

Page: cote 86, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:05 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=31
2026-12-02 11:45:31 UTC  CROP  P03 P03_c01.jpg scan_box=542,182,665,267 size=700x484
2026-12-02 11:45:31 UTC  CROP  P04 P04_c01.jpg scan_box=761,140,872,240 size=700x631
2026-12-02 11:45:31 UTC  CROP  P05 P05_c01.jpg scan_box=419,244,548,344 size=700x543
2026-12-02 11:45:32 UTC  CROP  P06 P06_c01.jpg scan_box=917,360,1095,433 size=700x287
2026-12-02 11:45:32 UTC  CROP  P08 P08_c01.jpg scan_box=997,432,1126,523 size=700x494
2026-12-02 11:45:32 UTC  CROP  P09 P09_c01.jpg scan_box=461,621,951,710 size=700x127
2026-12-02 11:45:32 UTC  CROP  P10 P10_c01.jpg scan_box=1179,631,1415,704 size=700x217
2026-12-02 11:45:33 UTC  CROP  P12 P12_c01.jpg scan_box=471,698,898,757 size=700x97
2026-12-02 11:45:33 UTC  CROP  P13 P13_c01.jpg scan_box=1190,695,1433,760 size=700x187
2026-12-02 11:45:33 UTC  CROP  P15 P15_c01.jpg scan_box=1323,727,1657,801 size=700x155
2026-12-02 11:45:33 UTC  CROP  P19 P19_c01.jpg scan_box=918,1116,1194,1235 size=700x302
2026-12-02 11:45:33 UTC  CROP  P20 P20_c01.jpg scan_box=643,1243,888,1345 size=700x291
2026-12-02 11:45:34 UTC  CROP  P22 P22_c01.jpg scan_box=720,1414,1211,1535 size=700x173
2026-12-02 11:45:34 UTC  CROP  P22 P22_c02.jpg scan_box=1079,1545,1243,1655 size=700x470
2026-12-02 11:45:34 UTC  CROP  P26 P26_c01.jpg scan_box=832,1958,1067,2041 size=700x247
2026-12-02 11:45:34 UTC  CROP  P28 P28_c01.jpg scan_box=596,2122,1206,2337 size=700x247 on=G05
2026-12-02 11:45:34 UTC  CROP  P29 P29_c01.jpg scan_box=1160,2051,1637,2190 size=700x204
2026-12-02 11:45:35 UTC  CROP  P31 P31_c01.jpg scan_box=518,2267,600,2341 size=700x632
2026-12-02 11:45:35 UTC  CROP  P32 P32_c01.jpg scan_box=1448,616,1675,800 size=700x567 on=page.jpg
2026-12-02 11:47:34 UTC  READINGS  places=19 letters=38 seen_sha256=2a2c20f918bb3a225d4051a0f3d6fb446237023faa6b5f076ee5f5ec3442f396
2026-12-02 11:48:51 UTC  CROP  P22 P22_c03.jpg scan_box=1208,1411,1488,1506 size=700x238
2026-12-02 11:48:51 UTC  CROP  P32 P32_c02.jpg scan_box=1559,664,1675,780 size=700x700 on=page.jpg
2026-12-02 11:48:51 UTC  CROP  P31 P31_c02.jpg scan_box=1191,2229,1362,2295 size=700x270
2026-12-02 11:50:08 UTC  CROP  X01 X01_c01.jpg scan_box=893,1109,1082,1245 size=700x504 on=G03
2026-12-02 11:50:08 UTC  CROP  X02 X02_c01.jpg scan_box=620,1235,799,1354 size=700x465 on=G03
2026-12-02 11:51:46 UTC  APPLY  places=19 changed=10 page_sha256=8aec6d2ac93c0f6707ec7d249a7b3e0dd04429364b889c4e2d6c484568437e05 answers_sha256=1460a4b88651682ec6dd8a89e28614053f4d80580784915f39f99084c821fcb1 unknown_commands=0
2026-12-02 11:51:46 UTC  DONE  all conditions hold
2026-12-02 12:18:07 UTC  APPLY  places=19 changed=10 page_sha256=8aec6d2ac93c0f6707ec7d249a7b3e0dd04429364b889c4e2d6c484568437e05 answers_sha256=398255339d34995449f6737ff23c5472eceadb9bed135fc0333b70e0c71b671b unknown_commands=0
2026-12-02 12:18:07 UTC  DONE  all conditions hold
2026-12-02 12:19:12 UTC  DONE  all conditions hold
```
