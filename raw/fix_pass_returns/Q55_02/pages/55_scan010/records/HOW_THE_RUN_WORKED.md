# How the run worked: Q55_02_55_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_02_55_010

Page: cote 55, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:49 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=18
2026-12-02 08:46:49 UTC  CROP  P01 P01_c01.jpg scan_box=281,93,418,166 size=700x373
2026-12-02 08:46:49 UTC  CROP  P02 P02_c01.jpg scan_box=1080,95,1318,182 size=700x256
2026-12-02 08:46:49 UTC  CROP  P03 P03_c01.jpg scan_box=407,204,668,295 size=700x244
2026-12-02 08:46:50 UTC  CROP  P04 P04_c01.jpg scan_box=1078,805,1368,917 size=700x270
2026-12-02 08:46:50 UTC  CROP  P05 P05_c01.jpg scan_box=482,1029,625,1129 size=700x490
2026-12-02 08:46:50 UTC  CROP  P06 P06_c01.jpg scan_box=744,1138,940,1218 size=700x286
2026-12-02 08:46:50 UTC  CROP  P07 P07_c01.jpg scan_box=607,1342,930,1433 size=700x197
2026-12-02 08:46:50 UTC  CROP  P08 P08_c01.jpg scan_box=1337,1331,1438,1424 size=700x645
2026-12-02 08:46:50 UTC  CROP  P09 P09_c01.jpg scan_box=1433,1328,1552,1428 size=700x588
2026-12-02 08:46:51 UTC  CROP  P10 P10_c01.jpg scan_box=350,1453,434,1544 size=646x700
2026-12-02 08:46:51 UTC  CROP  P11 P11_c01.jpg scan_box=960,1459,1068,1539 size=700x519
2026-12-02 08:46:51 UTC  CROP  P12 P12_c01.jpg scan_box=561,1539,827,1634 size=700x250
2026-12-02 08:46:51 UTC  CROP  P13 P13_c01.jpg scan_box=953,1635,1520,1732 size=700x120
2026-12-02 08:46:51 UTC  CROP  P14 P14_c01.jpg scan_box=542,1735,1195,1824 size=700x95
2026-12-02 08:46:52 UTC  CROP  P15 P15_c01.jpg scan_box=1234,1714,1381,1814 size=700x476
2026-12-02 08:46:52 UTC  CROP  P16 P16_c01.jpg scan_box=1280,1831,1423,1930 size=700x485
2026-12-02 08:46:52 UTC  CROP  P18 P18_c01.jpg scan_box=1087,1969,1443,2121 size=700x299
2026-12-02 08:46:52 UTC  CROP  P19 P19_c01.jpg scan_box=107,2010,402,2198 size=700x446 on=G04
2026-12-02 08:48:21 UTC  READINGS  places=18 letters=35 seen_sha256=f501ca58a30a7fba6f2e6866afeb14740f8915f56235b90dc6a4f6c16730a8ca
2026-12-02 08:51:00 UTC  CROP  X01 X01_c01.jpg scan_box=1230,1640,1550,1719 size=700x173 on=G03
2026-12-02 08:51:00 UTC  CROP  X02 X02_c01.jpg scan_box=464,1246,795,1340 size=700x199 on=G03
2026-12-02 08:53:45 UTC  APPLY  places=18 changed=8 page_sha256=07f1694af6000c7090740866c3f46868e11dd139883d47a5d56bf8b5525d64e1 answers_sha256=9fbe86c1b2813d4f348672a81ca3363defae8f235edecc976c78724ef91a7bff unknown_commands=0
2026-12-02 08:53:45 UTC  DONE  all conditions hold
2026-12-02 09:08:34 UTC  DONE  all conditions hold
```
