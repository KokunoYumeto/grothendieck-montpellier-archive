# How the run worked: Q134x2_18_134-2_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_18_134-2_011

Page: cote 134-2, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 13:06:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:40 UTC  PLACES  places=5 pictures=7 his=1 placed_by_map=11
2026-12-02 12:45:50 UTC  CROP  P02 P02_c01.jpg scan_box=1274,264,1397,353 size=700x507
2026-12-02 12:45:50 UTC  CROP  P03 P03_c01.jpg scan_box=1270,414,1666,622 size=700x368 on=page.jpg
2026-12-02 12:45:50 UTC  CROP  P04 P04_c01.jpg scan_box=506,564,1133,660 size=700x107
2026-12-02 12:45:51 UTC  CROP  P05 P05_c01.jpg scan_box=1426,642,1678,746 size=700x289 on=page.jpg
2026-12-02 12:45:51 UTC  CROP  P12 P12_c01.jpg scan_box=3,1256,152,1548 size=357x700 on=page.jpg
2026-12-02 12:46:48 UTC  READINGS  places=5 letters=10 seen_sha256=1bf92f95c48f885bf34af8adafcb825e5ac349c6da1784a2c56b2079f2b467f5
2026-12-02 12:47:50 UTC  CROP  X01 X01_c01.jpg scan_box=714,1595,900,1695 size=700x376 on=G05
2026-12-02 12:47:50 UTC  CROP  X02 X02_c01.jpg scan_box=657,1200,991,1288 size=700x184 on=G04
2026-12-02 12:47:50 UTC  CROP  X03 X03_c01.jpg scan_box=1232,1404,1483,1497 size=700x259 on=G05
2026-12-02 12:48:47 UTC  APPLY  places=5 changed=5 page_sha256=ba2e9571ad633b6b01ad5554766b8e117ccfe0c75185fbbcf4a8a23127285125 answers_sha256=56ab538bda9f5e381413e25ecaef53c4d5082cdb29506695391e2b84b40eb0e7 unknown_commands=0
2026-12-02 12:48:47 UTC  DONE  all conditions hold
2026-12-02 13:03:58 UTC  APPLY  places=5 changed=5 page_sha256=ba2e9571ad633b6b01ad5554766b8e117ccfe0c75185fbbcf4a8a23127285125 answers_sha256=56ab538bda9f5e381413e25ecaef53c4d5082cdb29506695391e2b84b40eb0e7 unknown_commands=0
2026-12-02 13:03:58 UTC  DONE  all conditions hold
2026-12-02 13:06:40 UTC  DONE  all conditions hold
```
