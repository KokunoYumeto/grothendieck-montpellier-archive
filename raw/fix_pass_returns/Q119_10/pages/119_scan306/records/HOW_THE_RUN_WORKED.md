# How the run worked: Q119_10_119_306

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_10_119_306

Page: cote 119, scan 306. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 7 |

| decided by | places |
|---|---|
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 4 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:10:18 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=7
2026-12-03 08:10:45 UTC  CROP  P03 P03_c01.jpg scan_box=647,930,1075,997 size=700x110
2026-12-03 08:10:46 UTC  CROP  P05 P05_c01.jpg scan_box=1242,1227,1312,1271 size=700x440
2026-12-03 08:10:46 UTC  CROP  P06 P06_c01.jpg scan_box=662,1435,709,1471 size=700x536
2026-12-03 08:10:46 UTC  CROP  P07 P07_c01.jpg scan_box=831,1513,889,1555 size=700x507
2026-12-03 08:11:07 UTC  READINGS  places=7 letters=14 seen_sha256=aa833b4b4a96fbfe34a7c752e5a026d036566b52ba494249d77a7db6476bcb78
2026-12-03 08:11:50 UTC  CROP  X01 X01_c01.jpg scan_box=1177,1761,1425,1822 size=700x172 on=page.jpg
2026-12-03 08:11:51 UTC  CROP  X02 X02_c01.jpg scan_box=383,1985,683,2045 size=700x140 on=page.jpg
2026-12-03 08:12:32 UTC  APPLY  places=7 changed=0 page_sha256=8ad830e12d4b99d46082dbc740581d35d5740e82f3900dc0b348975473c8d579 answers_sha256=4a4a22a07c195d546aeeda299a5c1ef68b6e46f0c4ae6c93408b482b00c4dbf2 unknown_commands=0
2026-12-03 08:12:32 UTC  DONE  all conditions hold
2026-12-03 08:24:04 UTC  APPLY  places=7 changed=0 page_sha256=e82f2637656a1002c5341934690117bc37e7a219f7d8b78de5741abd97983894 answers_sha256=4a4a22a07c195d546aeeda299a5c1ef68b6e46f0c4ae6c93408b482b00c4dbf2 unknown_commands=0
2026-12-03 08:24:04 UTC  DONE  all conditions hold
2026-12-03 08:25:13 UTC  DONE  all conditions hold
```
