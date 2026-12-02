# How the run worked: Q119_14_119_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_14_119_150

Page: cote 119, scan 150. Written by tools/done.py from out/progress.log, 2026-12-02 20:16:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 20:02:07 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=15
2026-12-02 20:04:18 UTC  CROP  P02 P02_c01.jpg scan_box=1000,60,1118,154 size=700x558
2026-12-02 20:04:19 UTC  CROP  P03 P03_c01.jpg scan_box=1181,69,1347,148 size=700x333
2026-12-02 20:04:19 UTC  CROP  P06 P06_c01.jpg scan_box=1023,240,1379,360 size=700x236
2026-12-02 20:04:19 UTC  CROP  P07 P07_c01.jpg scan_box=216,397,354,572 size=552x700 on=G01
2026-12-02 20:04:19 UTC  CROP  P08 P08_c01.jpg scan_box=281,562,681,766 size=700x357
2026-12-02 20:04:19 UTC  CROP  P08 P08_c02.jpg scan_box=667,702,939,986 size=670x700
2026-12-02 20:04:20 UTC  CROP  P08 P08_c03.jpg scan_box=616,954,934,1158 size=700x449
2026-12-02 20:04:20 UTC  CROP  P09 P09_c01.jpg scan_box=185,1242,309,1349 size=700x604 on=G03
2026-12-02 20:04:20 UTC  CROP  P13 P13_c01.jpg scan_box=1123,1433,1406,1517 size=700x208
2026-12-02 20:04:20 UTC  CROP  P14 P14_c01.jpg scan_box=495,1414,872,1654 size=700x446
2026-12-02 20:04:20 UTC  CROP  P14 P14_c02.jpg scan_box=592,1692,1038,1937 size=700x385
2026-12-02 20:04:20 UTC  CROP  P15 P15_c01.jpg scan_box=1301,1966,1528,2078 size=700x345
2026-12-02 20:04:21 UTC  CROP  P16 P16_c01.jpg scan_box=1360,899,1665,1227 size=651x700 on=G02
2026-12-02 20:04:21 UTC  CROP  P17 P17_c01.jpg scan_box=15,905,439,1260 size=700x586 on=page.jpg
2026-12-02 20:06:32 UTC  CROP  P19 P19_c01.jpg scan_box=181,1554,298,1649 size=700x568 on=G04
2026-12-02 20:07:00 UTC  READINGS  places=13 letters=23 seen_sha256=e4f7a494f1d0b11c13d9ce53a7be592452cbc4a9096557ac3f2b92d93951aedb
2026-12-02 20:09:27 UTC  CROP  P16 P16_c02.jpg scan_box=292,596,655,763 size=700x322 on=G02
2026-12-02 20:09:27 UTC  CROP  X01 X01_c01.jpg scan_box=925,1417,1397,1507 size=700x133 on=G03
2026-12-02 20:13:47 UTC  APPLY  places=13 changed=9 page_sha256=c0b447e476833e93145e627aa26298142a58db5276e36c82372a68d52a016e2d answers_sha256=bf833639f855e8f8ad1138fc8bced502985bb3df9ad54c677eb89d158a11054c unknown_commands=0
2026-12-02 20:13:47 UTC  DONE  all conditions hold
2026-12-02 20:15:16 UTC  APPLY  places=13 changed=9 page_sha256=c0b447e476833e93145e627aa26298142a58db5276e36c82372a68d52a016e2d answers_sha256=8190ccf2b1c983a90885f719f4743b86e60949775ffa838c25287c9ad2775ad1 unknown_commands=0
2026-12-02 20:15:17 UTC  DONE  all conditions hold
2026-12-02 20:15:51 UTC  DONE  all conditions hold
2026-12-02 20:16:39 UTC  DONE  all conditions hold
```
