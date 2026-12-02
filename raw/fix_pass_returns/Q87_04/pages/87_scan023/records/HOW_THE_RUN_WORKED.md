# How the run worked: Q87_04_87_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_04_87_023

Page: cote 87, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:45 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=14
2026-12-02 12:40:12 UTC  CROP  P01 P01_c01.jpg scan_box=767,87,998,173 size=700x261
2026-12-02 12:40:12 UTC  CROP  P02 P02_c01.jpg scan_box=1090,96,1514,174 size=700x129
2026-12-02 12:40:13 UTC  CROP  P06 P06_c01.jpg scan_box=956,258,1471,392 size=700x182
2026-12-02 12:40:14 UTC  CROP  P07 P07_c01.jpg scan_box=995,558,1098,689 size=550x700
2026-12-02 12:40:14 UTC  CROP  P07 P07_c02.jpg scan_box=563,558,983,690 size=700x220
2026-12-02 12:40:15 UTC  CROP  P09 P09_c01.jpg scan_box=639,1097,1036,1215 size=700x208
2026-12-02 12:40:15 UTC  CROP  P10 P10_c01.jpg scan_box=1069,1235,1206,1363 size=700x654
2026-12-02 12:40:16 UTC  CROP  P11 P11_c01.jpg scan_box=1411,1242,1663,1352 size=700x306
2026-12-02 12:40:17 UTC  CROP  P14 P14_c01.jpg scan_box=1079,1499,1645,1680 size=700x224
2026-12-02 12:40:18 UTC  CROP  P16 P16_c01.jpg scan_box=12,1176,329,1465 size=700x638 on=page.jpg
2026-12-02 12:41:26 UTC  READINGS  places=11 letters=22 seen_sha256=13537c1534045b23e908a2afb1f447fedf926c8b4a1d3b19eab222aba9c186b6
2026-12-02 12:43:47 UTC  CROP  P06 P06_c02.jpg scan_box=1046,313,1169,365 size=700x296
2026-12-02 12:43:48 UTC  CROP  P11 P11_c02.jpg scan_box=1542,1276,1621,1340 size=700x567
2026-12-02 12:45:18 UTC  APPLY  places=11 changed=3 page_sha256=4e668c64b3f7a611ca8ad06cb442887b76ab3f9d0b67fb26fbda948ec1b39162 answers_sha256=a602941bb4b0fdda5c8cf231e9cedfd9b6325a9fdfa0220683479cd836b64476 unknown_commands=0
2026-12-02 12:45:18 UTC  DONE  all conditions hold
2026-12-02 13:11:07 UTC  DONE  all conditions hold
```
