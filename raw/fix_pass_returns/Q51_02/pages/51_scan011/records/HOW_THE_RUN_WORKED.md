# How the run worked: Q51_02_51_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_02_51_011

Page: cote 51, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:21:37 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=32
2026-12-02 09:23:05 UTC  CROP  P04 P04_c01.jpg scan_box=1334,199,1565,305 size=700x321
2026-12-02 09:23:05 UTC  CROP  P06 P06_c01.jpg scan_box=620,364,872,430 size=700x183
2026-12-02 09:23:05 UTC  CROP  P08 P08_c01.jpg scan_box=560,666,896,772 size=700x221
2026-12-02 09:23:05 UTC  CROP  P12 P12_c01.jpg scan_box=365,986,482,1080 size=700x562
2026-12-02 09:23:06 UTC  CROP  P14 P14_c01.jpg scan_box=1040,1068,1410,1173 size=700x199
2026-12-02 09:23:06 UTC  CROP  P15 P15_c01.jpg scan_box=1238,1083,1400,1166 size=700x359
2026-12-02 09:23:06 UTC  CROP  P16 P16_c01.jpg scan_box=1096,1304,1199,1385 size=700x550
2026-12-02 09:23:06 UTC  CROP  P17 P17_c01.jpg scan_box=1465,1283,1660,1385 size=700x366
2026-12-02 09:23:06 UTC  CROP  P18 P18_c01.jpg scan_box=557,1413,675,1474 size=700x362
2026-12-02 09:23:06 UTC  CROP  P21 P21_c01.jpg scan_box=443,1806,577,1880 size=700x387
2026-12-02 09:23:07 UTC  CROP  P24 P24_c01.jpg scan_box=412,1983,613,2054 size=700x247
2026-12-02 09:23:07 UTC  CROP  P26 P26_c01.jpg scan_box=691,2028,890,2109 size=700x285
2026-12-02 09:23:07 UTC  CROP  P29 P29_c01.jpg scan_box=631,2098,1263,2142 size=700x49
2026-12-02 09:23:07 UTC  CROP  P32 P32_c01.jpg scan_box=1461,2083,1613,2137 size=700x249
2026-12-02 09:23:07 UTC  CROP  P33 P33_c01.jpg scan_box=49,1726,156,2039 size=239x700 on=page.jpg
2026-12-02 09:23:07 UTC  CROP  P34 P34_c01.jpg scan_box=38,453,339,949 size=425x700 on=page.jpg
2026-12-02 09:24:25 UTC  CROP  P03 P03_c01.jpg scan_box=313,206,440,270 size=700x353
2026-12-02 09:24:25 UTC  CROP  P14 P14_c02.jpg scan_box=710,1067,952,1174 size=700x310
2026-12-02 09:24:25 UTC  CROP  P15 P15_c02.jpg scan_box=383,1181,499,1260 size=700x477
2026-12-02 09:24:25 UTC  CROP  X01 X01_c01.jpg scan_box=1155,1486,1303,1572 size=700x407 on=G03
2026-12-02 09:24:26 UTC  CROP  P24 P24_c02.jpg scan_box=1389,1902,1463,1954 size=700x492
2026-12-02 09:24:26 UTC  CROP  P35 P35_c01.jpg scan_box=41,472,343,945 size=447x700 on=page.jpg
2026-12-02 09:25:41 UTC  READINGS  places=20 letters=36 seen_sha256=e78cd95f9bfb1c96fdd846cfa33144ae92ae6f0f8e8ff889359ba2a9bc19a1cd
2026-12-02 09:26:52 UTC  CROP  P25 P25_c01.jpg scan_box=1255,1982,1359,2035 size=700x357
2026-12-02 09:29:12 UTC  APPLY  places=20 changed=12 page_sha256=950af15ad0fa8e7ef2e37a0d81574af44abe45154f2a6e8865b1c6297970654d answers_sha256=e28b9c762216b058bf8abd4fc3d8634da1737925a58faeac0d682e27bf7fc188 unknown_commands=0
2026-12-02 09:29:12 UTC  DONE  all conditions hold
2026-12-02 09:35:07 UTC  APPLY  places=20 changed=13 page_sha256=be722a1fe13dd8277e3eca91cce8a3cee30503c7f3bea9425201b591c0efeb51 answers_sha256=ec8d57fca0778f9644251468b308cb79cc1ec1285ffc3aeb90e5d32e3dbb42b5 unknown_commands=0
2026-12-02 09:35:07 UTC  DONE  all conditions hold
2026-12-02 09:47:18 UTC  DONE  all conditions hold
```
