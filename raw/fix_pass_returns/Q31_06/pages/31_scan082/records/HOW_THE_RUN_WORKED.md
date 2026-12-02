# How the run worked: Q31_06_31_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_06_31_082

Page: cote 31, scan 82. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:45 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=13
2026-12-02 12:22:32 UTC  CROP  P03 P03_c01.jpg scan_box=451,313,754,439 size=700x291
2026-12-02 12:22:32 UTC  CROP  P03 P03_c02.jpg scan_box=1092,303,1272,399 size=700x373
2026-12-02 12:22:32 UTC  CROP  P04 P04_c01.jpg scan_box=1283,258,1658,347 size=700x166
2026-12-02 12:22:33 UTC  CROP  P05 P05_c01.jpg scan_box=1087,435,1235,523 size=700x416
2026-12-02 12:22:33 UTC  CROP  P06 P06_c01.jpg scan_box=312,566,496,641 size=700x285
2026-12-02 12:22:33 UTC  CROP  P07 P07_c01.jpg scan_box=1357,546,1538,638 size=700x356
2026-12-02 12:22:33 UTC  CROP  P09 P09_c01.jpg scan_box=532,811,654,890 size=700x453
2026-12-02 12:22:33 UTC  CROP  P10 P10_c01.jpg scan_box=1033,929,1183,1005 size=700x355
2026-12-02 12:22:34 UTC  CROP  P11 P11_c01.jpg scan_box=1341,921,1480,1002 size=700x408
2026-12-02 12:22:34 UTC  CROP  P13 P13_c01.jpg scan_box=1190,1007,1450,1110 size=700x277
2026-12-02 12:22:34 UTC  CROP  P14 P14_c01.jpg scan_box=27,2060,155,2180 size=700x656
2026-12-02 12:23:10 UTC  CROP  P11 P11_c02.jpg scan_box=319,1027,515,1112 size=700x304
2026-12-02 12:23:48 UTC  READINGS  places=10 letters=20 seen_sha256=fb6479a6cab00258031cdb4fb6ddda72bc99ce254a077b642dd8837b1d5ace44
2026-12-02 12:24:55 UTC  CROP  X01 X01_c01.jpg scan_box=629,1111,935,1227 size=700x265 on=page.jpg
2026-12-02 12:26:28 UTC  APPLY  places=10 changed=2 page_sha256=70f8ab4d4f3e07992579d4f1cf514d8fe83f9e9f5902ac3207460ceb57dda91d answers_sha256=8140da3912b4a8e2a86086c3fd2cba8a42a17bd24f16aa563c9264ee134b39b8 unknown_commands=0
2026-12-02 12:26:29 UTC  DONE  all conditions hold
2026-12-02 13:03:30 UTC  DONE  all conditions hold
```
