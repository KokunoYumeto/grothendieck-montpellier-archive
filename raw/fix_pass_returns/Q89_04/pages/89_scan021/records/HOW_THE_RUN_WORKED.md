# How the run worked: Q89_04_89_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_04_89_021

Page: cote 89, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:07 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=25
2026-12-02 11:51:44 UTC  CROP  P02 P02_c01.jpg scan_box=191,124,566,186 size=700x116
2026-12-02 11:51:45 UTC  CROP  P03 P03_c01.jpg scan_box=184,549,297,611 size=700x384 on=G03
2026-12-02 11:51:45 UTC  CROP  P05 P05_c01.jpg scan_box=593,717,784,814 size=700x355
2026-12-02 11:51:45 UTC  CROP  P06 P06_c01.jpg scan_box=383,794,555,847 size=700x216
2026-12-02 11:51:45 UTC  CROP  P07 P07_c01.jpg scan_box=931,777,1185,842 size=700x179
2026-12-02 11:51:45 UTC  CROP  P09 P09_c01.jpg scan_box=791,922,869,996 size=700x664
2026-12-02 11:51:45 UTC  CROP  P10 P10_c01.jpg scan_box=258,995,328,1069 size=662x700
2026-12-02 11:51:46 UTC  CROP  P11 P11_c01.jpg scan_box=430,1052,670,1127 size=700x219
2026-12-02 11:51:46 UTC  CROP  P13 P13_c01.jpg scan_box=218,1158,332,1204 size=700x282
2026-12-02 11:51:46 UTC  CROP  P15 P15_c01.jpg scan_box=188,1187,420,1249 size=700x187 on=G05
2026-12-02 11:51:46 UTC  CROP  P17 P17_c01.jpg scan_box=784,1223,859,1293 size=700x653
2026-12-02 11:51:46 UTC  CROP  P18 P18_c01.jpg scan_box=167,1347,321,1420 size=700x332
2026-12-02 11:51:47 UTC  CROP  P19 P19_c01.jpg scan_box=341,1354,537,1411 size=700x204
2026-12-02 11:51:47 UTC  CROP  P20 P20_c01.jpg scan_box=321,1430,551,1490 size=700x183
2026-12-02 11:51:47 UTC  CROP  P22 P22_c01.jpg scan_box=183,1555,238,1633 size=494x700
2026-12-02 11:51:47 UTC  CROP  P25 P25_c01.jpg scan_box=913,1627,1155,1666 size=700x113
2026-12-02 11:51:47 UTC  CROP  P27 P27_c01.jpg scan_box=5,680,250,1038 size=479x700 on=G03
2026-12-02 11:51:48 UTC  CROP  P28 P28_c01.jpg scan_box=18,1103,272,1351 size=700x683
2026-12-02 11:51:48 UTC  CROP  P28 P28_c02.jpg scan_box=2,1378,227,1627 size=633x700 on=G06
2026-12-02 11:53:59 UTC  READINGS  places=20 letters=40 seen_sha256=ce5dd081d1d4c709c017611bd434ba2021c7fb2a3b96585c39f7b8ad1772a6ed
2026-12-02 11:56:30 UTC  CROP  P02 P02_c02.jpg scan_box=342,124,598,181 size=700x156
2026-12-02 11:56:31 UTC  CROP  P09 P09_c02.jpg scan_box=569,918,756,997 size=700x296
2026-12-02 11:56:31 UTC  CROP  P22 P22_c02.jpg scan_box=866,1410,998,1499 size=700x472 on=G06
2026-12-02 11:56:31 UTC  CROP  P28 P28_c03.jpg scan_box=18,1256,214,1480 size=612x700
2026-12-02 12:00:28 UTC  APPLY  places=20 changed=7 page_sha256=8b2d16092776e283eff5c314183ea5eebb4b91d9ea2df0da5d13c473c7b39e23 answers_sha256=a33447da6e7cb62f2a817c13eb027e892fa6f179ad04d8b088ec511662d563a7 unknown_commands=0
2026-12-02 12:00:28 UTC  DONE  all conditions hold
2026-12-02 12:01:15 UTC  DONE  all conditions hold
```
