# How the run worked: Q161x3_01_161-3_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_01_161-3_007

Page: cote 161-3, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:46:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:30:37 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=18
2026-12-02 09:31:37 UTC  CROP  P03 P03_c01.jpg scan_box=469,251,760,306 size=700x132
2026-12-02 09:31:37 UTC  CROP  P04 P04_c01.jpg scan_box=224,301,849,373 size=700x81
2026-12-02 09:31:37 UTC  CROP  P04 P04_c02.jpg scan_box=858,299,1056,370 size=700x251
2026-12-02 09:31:37 UTC  CROP  P05 P05_c01.jpg scan_box=1167,440,1354,507 size=700x251
2026-12-02 09:31:37 UTC  CROP  P11 P11_c01.jpg scan_box=575,648,879,708 size=700x138
2026-12-02 09:31:38 UTC  CROP  P12 P12_c01.jpg scan_box=1269,648,1471,712 size=700x222
2026-12-02 09:31:38 UTC  CROP  P14 P14_c01.jpg scan_box=1285,717,1338,775 size=640x700
2026-12-02 09:31:38 UTC  CROP  P15 P15_c01.jpg scan_box=900,779,1238,929 size=700x311
2026-12-02 09:31:38 UTC  CROP  P17 P17_c01.jpg scan_box=1260,1201,1511,1282 size=700x226
2026-12-02 09:31:38 UTC  CROP  P18 P18_c01.jpg scan_box=837,1382,1289,1446 size=700x99
2026-12-02 09:31:38 UTC  CROP  P18 P18_c02.jpg scan_box=1266,1374,1708,1442 size=700x108
2026-12-02 09:31:39 UTC  CROP  P18 P18_c03.jpg scan_box=1216,1589,1710,1681 size=700x130
2026-12-02 09:32:36 UTC  READINGS  places=8 letters=15 seen_sha256=53de6c9b6b928093213042f2431a1e7b9ba3429c19992c49b8ffbe436578af61
2026-12-02 09:34:17 UTC  CROP  X01 X01_c01.jpg scan_box=1425,440,1600,504 size=700x256 on=G01
2026-12-02 09:34:17 UTC  CROP  X02 X02_c01.jpg scan_box=1135,576,1386,638 size=700x173 on=G02
2026-12-02 09:35:46 UTC  APPLY  places=8 changed=7 page_sha256=0d01f9093c4381213a3c3979c52c4b265499e733108a261bc53bd0507785e2ae answers_sha256=da96b2289eb348e47b65d9d4c5b83d5336a1ac32a6d47a4360c92672b603582b unknown_commands=0
2026-12-02 09:35:46 UTC  DONE  all conditions hold
2026-12-02 09:46:16 UTC  DONE  all conditions hold
```
