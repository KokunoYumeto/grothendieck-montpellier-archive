# How the run worked: Q82_14_82_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_14_82_074

Page: cote 82, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:38 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=16
2026-12-02 12:55:32 UTC  CROP  P01 P01_c01.jpg scan_box=1231,302,1367,374 size=700x371
2026-12-02 12:55:32 UTC  CROP  P05 P05_c01.jpg scan_box=1353,761,1524,866 size=700x430
2026-12-02 12:55:32 UTC  CROP  P08 P08_c01.jpg scan_box=1432,1123,1660,1226 size=700x316
2026-12-02 12:55:33 UTC  CROP  P10 P10_c01.jpg scan_box=1123,1355,1285,1460 size=700x454
2026-12-02 12:55:33 UTC  CROP  P11 P11_c01.jpg scan_box=1298,1354,1426,1460 size=700x580
2026-12-02 12:55:33 UTC  CROP  P13 P13_c01.jpg scan_box=322,1774,548,1893 size=700x369
2026-12-02 12:55:33 UTC  CROP  P14 P14_c01.jpg scan_box=707,1753,810,1871 size=611x700
2026-12-02 12:55:34 UTC  CROP  P15 P15_c01.jpg scan_box=689,1888,888,2035 size=700x517
2026-12-02 12:55:34 UTC  CROP  P15 P15_c02.jpg scan_box=1059,1863,1232,1981 size=700x477
2026-12-02 12:55:34 UTC  CROP  P16 P16_c01.jpg scan_box=750,2165,1128,2307 size=700x263
2026-12-02 12:55:34 UTC  CROP  P16 P16_c02.jpg scan_box=1174,2154,1342,2250 size=700x400
2026-12-02 12:56:24 UTC  READINGS  places=12 letters=24 seen_sha256=efadfe2088e938293a55825541ba9cdb44359e9088130bb7be1f68255839d6de
2026-12-02 12:57:03 UTC  CROP  P04 P04_c01.jpg scan_box=1367,639,1657,745 size=700x256
2026-12-02 12:57:03 UTC  CROP  P07 P07_c01.jpg scan_box=938,1015,1194,1121 size=700x290
2026-12-02 12:58:14 UTC  APPLY  places=12 changed=2 page_sha256=939f1d2c4275ab9e7e42b41361eb63617b1364124b3268e42e38370c3239dc81 answers_sha256=60cdc3f6c6b5e07ca932a1d6e0b710c4e534e791adb17fec3754845d52c78ad5 unknown_commands=0
2026-12-02 12:58:15 UTC  DONE  all conditions hold
2026-12-02 13:18:54 UTC  DONE  all conditions hold
```
