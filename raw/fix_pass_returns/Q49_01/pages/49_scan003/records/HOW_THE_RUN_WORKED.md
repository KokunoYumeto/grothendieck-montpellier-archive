# How the run worked: Q49_01_49_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q49_01_49_003

Page: cote 49, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:45:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:57 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=25
2026-12-02 08:52:31 UTC  CROP  P02 P02_c01.jpg scan_box=237,212,376,308 size=700x483
2026-12-02 08:52:31 UTC  CROP  P03 P03_c01.jpg scan_box=371,192,533,290 size=700x423
2026-12-02 08:52:31 UTC  CROP  P05 P05_c01.jpg scan_box=421,298,491,338 size=700x400
2026-12-02 08:52:31 UTC  CROP  P06 P06_c01.jpg scan_box=387,330,444,399 size=578x700
2026-12-02 08:52:31 UTC  CROP  P07 P07_c01.jpg scan_box=1005,351,1094,424 size=700x574
2026-12-02 08:52:31 UTC  CROP  P08 P08_c01.jpg scan_box=1264,351,1613,428 size=700x154
2026-12-02 08:52:32 UTC  CROP  P09 P09_c01.jpg scan_box=907,422,1036,505 size=700x450
2026-12-02 08:52:32 UTC  CROP  P12 P12_c01.jpg scan_box=351,581,464,641 size=700x372
2026-12-02 08:52:32 UTC  CROP  P13 P13_c01.jpg scan_box=308,706,450,763 size=700x281
2026-12-02 08:52:32 UTC  CROP  P15 P15_c01.jpg scan_box=277,896,799,1077 size=700x243
2026-12-02 08:52:33 UTC  CROP  P16 P16_c01.jpg scan_box=749,1053,966,1149 size=700x310
2026-12-02 08:52:33 UTC  CROP  P17 P17_c01.jpg scan_box=455,1141,683,1245 size=700x319
2026-12-02 08:52:33 UTC  CROP  P18 P18_c01.jpg scan_box=942,1259,1202,1347 size=700x237
2026-12-02 08:52:33 UTC  CROP  P19 P19_c01.jpg scan_box=1023,1432,1136,1517 size=700x527
2026-12-02 08:52:33 UTC  CROP  P21 P21_c01.jpg scan_box=298,1720,420,1810 size=700x516
2026-12-02 08:52:34 UTC  CROP  P22 P22_c01.jpg scan_box=480,1732,639,1803 size=700x313
2026-12-02 08:52:34 UTC  CROP  P25 P25_c01.jpg scan_box=510,2043,803,2120 size=700x184
2026-12-02 08:52:34 UTC  CROP  P25 P25_c02.jpg scan_box=915,2040,1517,2121 size=700x94
2026-12-02 08:52:34 UTC  CROP  P26 P26_c01.jpg scan_box=11,303,281,726 size=447x700 on=page.jpg
2026-12-02 08:52:34 UTC  CROP  P26 P26_c02.jpg scan_box=11,721,410,1307 size=477x700 on=page.jpg
2026-12-02 08:55:19 UTC  READINGS  places=18 letters=34 seen_sha256=7ad8977a68036481d55c831c1706ba2d994e9a41e21830db5c950cbbc0b76eaa
2026-12-02 08:57:10 UTC  CROP  P25 P25_c03.jpg scan_box=714,2063,791,2114 size=700x464
2026-12-02 08:57:10 UTC  CROP  P26 P26_c03.jpg scan_box=3,1044,364,1326 size=700x547 on=page.jpg
2026-12-02 09:00:09 UTC  APPLY  places=18 changed=8 page_sha256=dd34578fb098ab3827c537267e0dfc7689415bca23e683b4c96d01760159ee4f answers_sha256=1b4f6e74c31eb1e0bfad17bccb3ed08c0692258e7d5168bda27bc856196422bc unknown_commands=0
2026-12-02 09:00:09 UTC  DONE  all conditions hold
2026-12-02 09:43:10 UTC  APPLY  places=18 changed=8 page_sha256=dd34578fb098ab3827c537267e0dfc7689415bca23e683b4c96d01760159ee4f answers_sha256=ca1463e386eaeeb65a0b359ff0267823ce6af68d439efa0fac942575cd5f27be unknown_commands=0
2026-12-02 09:43:10 UTC  DONE  all conditions hold
2026-12-02 09:45:19 UTC  DONE  all conditions hold
```
