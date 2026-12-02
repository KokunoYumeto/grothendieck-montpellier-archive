# How the run worked: Q60_06_60_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_06_60_037

Page: cote 60, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 13:48:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 11 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:23:37 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=16
2026-12-02 13:24:57 UTC  CROP  P01 P01_c01.jpg scan_box=825,88,1401,197 size=700x132
2026-12-02 13:24:57 UTC  CROP  P02 P02_c01.jpg scan_box=1289,176,1402,267 size=700x564
2026-12-02 13:24:57 UTC  CROP  P03 P03_c01.jpg scan_box=1033,292,1392,383 size=700x177
2026-12-02 13:24:57 UTC  CROP  P04 P04_c01.jpg scan_box=901,369,1052,470 size=700x468
2026-12-02 13:24:57 UTC  CROP  P05 P05_c01.jpg scan_box=811,590,963,680 size=700x414
2026-12-02 13:24:58 UTC  CROP  P06 P06_c01.jpg scan_box=951,603,1137,708 size=700x395
2026-12-02 13:24:58 UTC  CROP  P07 P07_c01.jpg scan_box=240,722,482,827 size=700x304
2026-12-02 13:24:58 UTC  CROP  P08 P08_c01.jpg scan_box=1230,693,1387,785 size=700x410
2026-12-02 13:24:58 UTC  CROP  P09 P09_c01.jpg scan_box=224,803,362,952 size=648x700 on=page.jpg
2026-12-02 13:24:58 UTC  CROP  P10 P10_c01.jpg scan_box=373,844,507,901 size=700x298
2026-12-02 13:24:58 UTC  CROP  P11 P11_c01.jpg scan_box=1307,1011,1453,1092 size=700x388
2026-12-02 13:24:59 UTC  CROP  P12 P12_c01.jpg scan_box=1044,1107,1465,1197 size=700x150
2026-12-02 13:24:59 UTC  CROP  P13 P13_c01.jpg scan_box=619,1219,860,1311 size=700x267
2026-12-02 13:24:59 UTC  CROP  P14 P14_c01.jpg scan_box=536,1317,923,1409 size=700x166
2026-12-02 13:24:59 UTC  CROP  P15 P15_c01.jpg scan_box=943,1315,1029,1390 size=700x610
2026-12-02 13:24:59 UTC  CROP  P16 P16_c01.jpg scan_box=1294,1278,1535,1354 size=700x221
2026-12-02 13:26:36 UTC  READINGS  places=16 letters=25 seen_sha256=5bd033f5460f838ee94a4c06e8cf0b33fbb369489cc2a4269f20b7f567f2547e
2026-12-02 13:28:16 UTC  CROP  X02 X02_c01.jpg scan_box=217,191,735,281 size=700x122 on=G01
2026-12-02 13:28:16 UTC  CROP  X03 X03_c01.jpg scan_box=213,286,521,388 size=700x232 on=G01
2026-12-02 13:28:16 UTC  CROP  X04 X04_c01.jpg scan_box=1306,1103,1488,1191 size=700x338 on=G03
2026-12-02 13:36:27 UTC  APPLY  places=16 changed=16 page_sha256=53013a0edaa7c52206ec5620795dad532834a058f7fd9f6d9e6cd6cb6ac9ffcf answers_sha256=24b91ed3f3b2f00a8b6967bb8fef25691b6c10c54968d3db845f2c9fa3644431 unknown_commands=0
2026-12-02 13:36:27 UTC  DONE  all conditions hold
2026-12-02 13:48:15 UTC  DONE  all conditions hold
```
