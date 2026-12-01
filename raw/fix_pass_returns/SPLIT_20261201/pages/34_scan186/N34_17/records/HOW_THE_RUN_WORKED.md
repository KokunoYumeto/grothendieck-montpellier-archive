# How the run worked: N34_17_34_186

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_17_34_186

Page: cote 34, scan 186. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:50:11 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=5
2026-12-01 17:51:13 UTC  CROP  P02 P02_c01.jpg scan_box=540,257,664,333 size=700x429
2026-12-01 17:51:13 UTC  CROP  P02 P02_c02.jpg scan_box=749,258,966,341 size=700x268
2026-12-01 17:51:13 UTC  CROP  P04 P04_c01.jpg scan_box=1026,847,1389,998 size=700x291
2026-12-01 17:51:14 UTC  CROP  P05 P05_c01.jpg scan_box=790,1001,940,1103 size=700x476
2026-12-01 17:51:14 UTC  CROP  P05 P05_c02.jpg scan_box=994,1002,1133,1101 size=700x499
2026-12-01 17:51:14 UTC  CROP  P06 P06_c01.jpg scan_box=456,1129,807,1230 size=700x201
2026-12-01 17:51:14 UTC  CROP  P17 P17_c01.jpg scan_box=494,1865,611,1991 size=650x700
2026-12-01 17:51:15 UTC  CROP  P17 P17_c02.jpg scan_box=743,1838,863,1927 size=700x519
2026-12-01 17:51:15 UTC  CROP  P17 P17_c03.jpg scan_box=1060,1808,1200,1909 size=700x505
2026-12-01 17:51:15 UTC  CROP  P17 P17_c04.jpg scan_box=1493,1793,1655,1899 size=700x458
2026-12-01 17:51:16 UTC  CROP  P19 P19_c01.jpg scan_box=1346,1002,1619,1164 size=700x415 on=G02
2026-12-01 17:52:14 UTC  READINGS  places=6 letters=12 seen_sha256=e1b6a6ae8a7b8160aaae45a9bc5ef31d9933930859f6cea5bb9e9d0358389ae7
2026-12-01 17:53:12 UTC  CROP  P17 P17_c05.jpg scan_box=703,1968,990,2107 size=700x339
2026-12-01 17:54:49 UTC  APPLY  places=6 changed=4 page_sha256=27a1e76aad761af1b089ee1e798d8eddbfb44040abbe84aefbcfe17442b81424 answers_sha256=6da5bd1d2cbe4eae12ee909324d6bd020a4cf53c381a305cc17eeb3be24864d6 unknown_commands=0
2026-12-01 17:54:50 UTC  DONE  all conditions hold
2026-12-01 18:09:48 UTC  DONE  all conditions hold
```
