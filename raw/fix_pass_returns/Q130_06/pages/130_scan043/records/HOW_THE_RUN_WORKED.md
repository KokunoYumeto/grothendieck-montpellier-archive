# How the run worked: Q130_06_130_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_06_130_043

Page: cote 130, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:10:49 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=18
2026-12-02 13:12:07 UTC  CROP  P01 P01_c01.jpg scan_box=549,149,747,241 size=700x325
2026-12-02 13:12:08 UTC  CROP  P01 P01_c02.jpg scan_box=778,136,1058,266 size=700x325
2026-12-02 13:12:08 UTC  CROP  P03 P03_c01.jpg scan_box=879,341,1066,493 size=700x569
2026-12-02 13:12:08 UTC  CROP  P04 P04_c01.jpg scan_box=965,586,1302,745 size=700x330 on=G01
2026-12-02 13:12:08 UTC  CROP  P05 P05_c01.jpg scan_box=528,775,761,897 size=700x367
2026-12-02 13:12:08 UTC  CROP  P05 P05_c02.jpg scan_box=1002,801,1305,887 size=700x199
2026-12-02 13:12:09 UTC  CROP  P06 P06_c01.jpg scan_box=274,892,726,1024 size=700x204
2026-12-02 13:12:09 UTC  CROP  P07 P07_c01.jpg scan_box=747,950,1049,1035 size=700x197
2026-12-02 13:12:09 UTC  CROP  P09 P09_c01.jpg scan_box=860,1143,1039,1250 size=700x418
2026-12-02 13:12:09 UTC  CROP  P10 P10_c01.jpg scan_box=885,1254,1147,1364 size=700x294
2026-12-02 13:12:09 UTC  CROP  P10 P10_c02.jpg scan_box=1203,1245,1424,1338 size=700x295
2026-12-02 13:12:09 UTC  CROP  P11 P11_c01.jpg scan_box=870,1366,1194,1451 size=700x184
2026-12-02 13:12:10 UTC  CROP  P12 P12_c01.jpg scan_box=1356,1609,1559,1693 size=700x290
2026-12-02 13:12:10 UTC  CROP  P13 P13_c01.jpg scan_box=304,1741,789,1851 size=700x159
2026-12-02 13:12:10 UTC  CROP  P14 P14_c01.jpg scan_box=795,1760,984,1858 size=700x363
2026-12-02 13:12:10 UTC  CROP  P15 P15_c01.jpg scan_box=294,1859,452,1983 size=700x549
2026-12-02 13:12:10 UTC  CROP  P16 P16_c01.jpg scan_box=392,1893,537,1968 size=700x362
2026-12-02 13:12:10 UTC  CROP  P17 P17_c01.jpg scan_box=1123,1857,1341,1939 size=700x263
2026-12-02 13:14:04 UTC  READINGS  places=16 letters=32 seen_sha256=4647c4d722b2b8e0a3ed548ecb0f7e18ba90627bee13982562b85294467fe693
2026-12-02 13:14:22 UTC  CROP  P04 P04_c02.jpg scan_box=1112,591,1290,672 size=700x319 on=G01
2026-12-02 13:14:22 UTC  CROP  P06 P06_c02.jpg scan_box=1065,947,1356,1038 size=700x219
2026-12-02 13:14:23 UTC  CROP  P13 P13_c02.jpg scan_box=1234,1760,1567,1848 size=700x185
2026-12-02 13:17:38 UTC  APPLY  places=16 changed=8 page_sha256=d2090ce8b02a50a8a35b6e542463113ebe6685e3656736610a662d1ded563871 answers_sha256=592caecc31a28a7bc55301c9b6dfe7000962734da8561b0bea6cce6371222110 unknown_commands=0
2026-12-02 13:17:39 UTC  DONE  all conditions hold
2026-12-02 13:44:02 UTC  DONE  all conditions hold
```
