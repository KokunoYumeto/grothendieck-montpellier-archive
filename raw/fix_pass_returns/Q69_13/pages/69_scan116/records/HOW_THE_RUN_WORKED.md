# How the run worked: Q69_13_69_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_13_69_116

Page: cote 69, scan 116. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:09 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=17
2026-12-02 11:59:37 UTC  CROP  P01 P01_c01.jpg scan_box=184,22,453,324 size=624x700 on=page.jpg
2026-12-02 11:59:37 UTC  CROP  P02 P02_c01.jpg scan_box=572,263,830,335 size=700x195
2026-12-02 11:59:38 UTC  CROP  P03 P03_c01.jpg scan_box=607,420,907,479 size=700x138
2026-12-02 11:59:38 UTC  CROP  P04 P04_c01.jpg scan_box=960,413,1188,645 size=688x700
2026-12-02 11:59:38 UTC  CROP  P05 P05_c01.jpg scan_box=626,656,918,730 size=700x177
2026-12-02 11:59:38 UTC  CROP  P06 P06_c01.jpg scan_box=509,727,854,953 size=700x459
2026-12-02 11:59:38 UTC  CROP  P07 P07_c01.jpg scan_box=1140,812,1383,880 size=700x196
2026-12-02 11:59:38 UTC  CROP  P08 P08_c01.jpg scan_box=405,927,650,1026 size=700x283 on=G03
2026-12-02 11:59:39 UTC  CROP  P08 P08_c02.jpg scan_box=1067,890,1473,1004 size=700x197 on=page.jpg
2026-12-02 11:59:39 UTC  CROP  P09 P09_c01.jpg scan_box=859,888,1177,1233 size=645x700
2026-12-02 11:59:39 UTC  CROP  P11 P11_c01.jpg scan_box=102,1049,432,1231 size=700x386
2026-12-02 11:59:39 UTC  CROP  P12 P12_c01.jpg scan_box=129,1242,307,1323 size=700x319
2026-12-02 11:59:39 UTC  CROP  P13 P13_c01.jpg scan_box=567,1163,806,1310 size=700x431
2026-12-02 11:59:39 UTC  CROP  P13 P13_c02.jpg scan_box=898,1239,1315,1374 size=700x227
2026-12-02 11:59:39 UTC  CROP  P14 P14_c01.jpg scan_box=1042,1410,1482,1578 size=700x267
2026-12-02 12:00:38 UTC  CROP  P15 P15_c01.jpg scan_box=176,1492,519,1716 size=700x457
2026-12-02 12:00:38 UTC  CROP  P16 P16_c01.jpg scan_box=441,1541,1038,1676 size=700x158
2026-12-02 12:00:38 UTC  CROP  P16 P16_c02.jpg scan_box=637,1661,883,1801 size=700x398
2026-12-02 12:00:39 UTC  CROP  P16 P16_c03.jpg scan_box=981,1716,1248,1806 size=700x236
2026-12-02 12:00:39 UTC  CROP  P17 P17_c01.jpg scan_box=565,1845,987,1939 size=700x156
2026-12-02 12:00:39 UTC  CROP  P17 P17_c02.jpg scan_box=1111,1802,1337,1946 size=700x446 on=page.jpg
2026-12-02 12:00:39 UTC  CROP  P17 P17_c03.jpg scan_box=1038,1927,1344,2079 size=700x348 on=page.jpg
2026-12-02 12:00:39 UTC  CROP  P10 P10_c01.jpg scan_box=322,1035,510,1114 size=700x294
2026-12-02 12:01:47 UTC  READINGS  places=16 letters=32 seen_sha256=76b71235f59ab742a2cb60c0e4d32087b35ecb12c2facc69c6faf3ff66a9ab83
2026-12-02 12:03:35 UTC  CROP  P08 P08_c03.jpg scan_box=488,931,642,1018 size=700x395 on=G03
2026-12-02 12:03:35 UTC  CROP  P13 P13_c03.jpg scan_box=590,1300,682,1412 size=575x700
2026-12-02 12:03:36 UTC  CROP  P15 P15_c02.jpg scan_box=811,1577,906,1640 size=700x464 on=G05
2026-12-02 12:06:12 UTC  APPLY  places=16 changed=9 page_sha256=caf82892461bfee1ee771dc3f2d4a7559811f71b2cf84f1f915a752e3f58ef34 answers_sha256=fa1168e0be1866c79ca200d13a5e4ce0708a070bdf12c9f529f35ddb80fff534 unknown_commands=2
2026-12-02 12:06:13 UTC  DONE  all conditions hold
2026-12-02 12:07:58 UTC  APPLY  places=16 changed=9 page_sha256=1e32f19aa79b717c372520a628e05c05d37853f1c0aedbda4202367d86fad500 answers_sha256=ad37853ee4d81ba88e5852ce7e7a2f72f170e9c88a84db19ae2d4277aacb703b unknown_commands=0
2026-12-02 12:07:58 UTC  DONE  all conditions hold
2026-12-02 12:17:29 UTC  DONE  all conditions hold
```
