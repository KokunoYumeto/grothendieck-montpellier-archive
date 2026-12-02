# How the run worked: Q135_09_135_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_09_135_056

Page: cote 135, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:08:06 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=8
2026-12-02 13:08:56 UTC  CROP  P01 P01_c01.jpg scan_box=505,1065,586,1148 size=683x700 on=G02
2026-12-02 13:08:57 UTC  CROP  P01 P01_c02.jpg scan_box=773,1156,920,1232 size=700x362 on=G02
2026-12-02 13:08:57 UTC  CROP  P01 P01_c03.jpg scan_box=389,56,745,143 size=700x171
2026-12-02 13:08:57 UTC  CROP  P02 P02_c01.jpg scan_box=303,1277,601,1389 size=700x263 on=G03
2026-12-02 13:08:57 UTC  CROP  P02 P02_c02.jpg scan_box=855,1389,929,1485 size=540x700 on=G03
2026-12-02 13:08:57 UTC  CROP  P02 P02_c03.jpg scan_box=615,1290,742,1366 size=700x419 on=G03
2026-12-02 13:08:58 UTC  CROP  P03 P03_c01.jpg scan_box=1546,1387,1637,1480 size=685x700
2026-12-02 13:08:58 UTC  CROP  P03 P03_c02.jpg scan_box=1428,1485,1681,1555 size=700x194
2026-12-02 13:08:58 UTC  CROP  P03 P03_c03.jpg scan_box=1157,1279,1313,1383 size=700x467
2026-12-02 13:08:58 UTC  CROP  P04 P04_c01.jpg scan_box=359,1608,431,1673 size=700x632
2026-12-02 13:08:58 UTC  CROP  P07 P07_c01.jpg scan_box=691,2000,1086,2126 size=700x223
2026-12-02 13:09:52 UTC  READINGS  places=5 letters=10 seen_sha256=a87aa9457d9571c20dce81b7ed8ed82a46156bc3a281cfd204da679687b5d892
2026-12-02 13:11:05 UTC  APPLY  places=5 changed=2 page_sha256=d3a41fbfad3ac5e23f33214273fbd4b8b6d313f9d864f71b7ba45837869d3708 answers_sha256=83f25a097cd530876fc3879bc1e125eb97d7594c30235f4591817ed047e6dcb6 unknown_commands=0
2026-12-02 13:11:05 UTC  DONE  all conditions hold
2026-12-02 13:23:02 UTC  DONE  all conditions hold
```
