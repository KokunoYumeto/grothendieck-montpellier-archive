# How the run worked: Q94_04_94_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_04_94_023

Page: cote 94, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:41 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=16
2026-12-02 11:56:17 UTC  CROP  P01 P01_c01.jpg scan_box=248,48,367,121 size=700x429
2026-12-02 11:56:17 UTC  CROP  P02 P02_c01.jpg scan_box=197,86,468,163 size=700x199
2026-12-02 11:56:17 UTC  CROP  P03 P03_c01.jpg scan_box=249,140,530,221 size=700x202
2026-12-02 11:56:18 UTC  CROP  P04 P04_c01.jpg scan_box=723,138,917,202 size=700x231
2026-12-02 11:56:18 UTC  CROP  P05 P05_c01.jpg scan_box=1042,211,1482,313 size=700x162
2026-12-02 11:56:18 UTC  CROP  P08 P08_c01.jpg scan_box=1360,588,1445,664 size=700x626
2026-12-02 11:56:18 UTC  CROP  P11 P11_c01.jpg scan_box=1187,1039,1443,1119 size=700x219
2026-12-02 11:56:18 UTC  CROP  P12 P12_c01.jpg scan_box=282,1151,500,1236 size=700x273
2026-12-02 11:56:18 UTC  CROP  P16 P16_c01.jpg scan_box=406,1981,597,2075 size=700x345
2026-12-02 11:57:23 UTC  READINGS  places=9 letters=18 seen_sha256=7572d1404634ee7ad62fc886a299b8335ab3757df251888a465308882c7f1480
2026-12-02 11:58:04 UTC  CROP  X01 X01_c01.jpg scan_box=289,1495,684,1602 size=700x190 on=page.jpg
2026-12-02 11:58:04 UTC  CROP  X02 X02_c01.jpg scan_box=365,1313,958,1447 size=700x158 on=page.jpg
2026-12-02 11:59:01 UTC  APPLY  places=9 changed=6 page_sha256=0d9f5e618b37522b6b43d582f471a8ad54c8ea02ecb64830116191d7a370c86b answers_sha256=70bc8841c772aa8ec8025dc9ca6bc3c261fde5053ceb0455579818050db04d56 unknown_commands=0
2026-12-02 11:59:01 UTC  DONE  all conditions hold
2026-12-02 12:05:56 UTC  DONE  all conditions hold
```
