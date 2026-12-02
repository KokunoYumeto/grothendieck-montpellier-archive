# How the run worked: Q31_08_31_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_08_31_097

Page: cote 31, scan 97. Written by tools/done.py from out/progress.log, 2026-12-02 09:09:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:55:39 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=22
2026-12-02 08:56:21 UTC  CROP  P01 P01_c01.jpg scan_box=381,428,581,501 size=700x256
2026-12-02 08:56:21 UTC  CROP  P02 P02_c01.jpg scan_box=1103,404,1317,478 size=700x242
2026-12-02 08:56:21 UTC  CROP  P03 P03_c01.jpg scan_box=1356,408,1450,484 size=700x566
2026-12-02 08:56:21 UTC  CROP  P04 P04_c01.jpg scan_box=606,514,839,592 size=700x234
2026-12-02 08:56:21 UTC  CROP  P05 P05_c01.jpg scan_box=391,630,615,710 size=700x250
2026-12-02 08:56:22 UTC  CROP  P06 P06_c01.jpg scan_box=911,617,1448,704 size=700x113
2026-12-02 08:56:22 UTC  CROP  P07 P07_c01.jpg scan_box=626,798,1031,951 size=700x264 on=G02
2026-12-02 08:56:22 UTC  CROP  P08 P08_c01.jpg scan_box=1179,807,1335,926 size=700x534 on=G02
2026-12-02 08:56:22 UTC  CROP  P09 P09_c01.jpg scan_box=1469,969,1652,1054 size=700x325
2026-12-02 08:56:22 UTC  CROP  P10 P10_c01.jpg scan_box=544,1096,789,1187 size=700x260
2026-12-02 08:56:22 UTC  CROP  P11 P11_c01.jpg scan_box=863,1082,1013,1167 size=700x397
2026-12-02 08:56:23 UTC  CROP  P12 P12_c01.jpg scan_box=1116,1082,1293,1181 size=700x392
2026-12-02 08:56:23 UTC  CROP  P12 P12_c02.jpg scan_box=1339,1080,1611,1176 size=700x247
2026-12-02 08:56:23 UTC  CROP  P13 P13_c01.jpg scan_box=429,1240,526,1311 size=700x512
2026-12-02 08:56:23 UTC  CROP  P15 P15_c01.jpg scan_box=692,1235,782,1299 size=700x498
2026-12-02 08:56:23 UTC  CROP  P17 P17_c01.jpg scan_box=1271,1309,1532,1378 size=700x185
2026-12-02 08:56:23 UTC  CROP  P18 P18_c01.jpg scan_box=443,1594,782,1755 size=700x332
2026-12-02 08:56:23 UTC  CROP  P19 P19_c01.jpg scan_box=1039,1569,1639,1670 size=700x118
2026-12-02 08:56:24 UTC  CROP  P20 P20_c01.jpg scan_box=790,1760,1448,1872 size=700x119
2026-12-02 08:56:24 UTC  CROP  P21 P21_c01.jpg scan_box=482,1908,786,1994 size=700x198
2026-12-02 08:56:24 UTC  CROP  P24 P24_c01.jpg scan_box=15,1198,402,1612 size=654x700 on=page.jpg
2026-12-02 08:57:43 UTC  READINGS  places=21 letters=41 seen_sha256=6d3dbc8139d6114a23ca659ae98bf6dacbcaa28b81a526159a302ddb54a6f254
2026-12-02 08:58:54 UTC  CROP  P01 P01_c02.jpg scan_box=1433,316,1591,396 size=700x354
2026-12-02 08:58:55 UTC  CROP  X01 X01_c01.jpg scan_box=38,858,348,1106 size=700x560 on=page.jpg
2026-12-02 09:00:48 UTC  APPLY  places=21 changed=4 page_sha256=d80d1d2aa9e28a222c0e1a06232093a4ad4b9746d6b9133a3c55728ec9cfe4e4 answers_sha256=2a082b4aae1037ca67646e4ee7bf4b9f8b8e82a169123ad14b56ad09efb89aa0 unknown_commands=0
2026-12-02 09:00:48 UTC  DONE  all conditions hold
2026-12-02 09:09:19 UTC  DONE  all conditions hold
```
