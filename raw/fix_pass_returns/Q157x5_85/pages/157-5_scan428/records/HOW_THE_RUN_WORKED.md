# How the run worked: Q157x5_85_157-5_428

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_85_157-5_428

Page: cote 157-5, scan 428. Written by tools/done.py from out/progress.log, 2026-12-03 16:18:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:03 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=23
2026-12-03 15:59:47 UTC  CROP  P02 P02_c01.jpg scan_box=556,370,844,481 size=700x270
2026-12-03 15:59:48 UTC  CROP  P04 P04_c01.jpg scan_box=425,432,640,539 size=700x348
2026-12-03 15:59:48 UTC  CROP  P05 P05_c01.jpg scan_box=687,437,839,529 size=700x424
2026-12-03 15:59:48 UTC  CROP  P06 P06_c01.jpg scan_box=966,472,1068,574 size=700x700
2026-12-03 15:59:48 UTC  CROP  P11 P11_c01.jpg scan_box=1403,946,1611,1093 size=700x495
2026-12-03 15:59:49 UTC  CROP  P15 P15_c01.jpg scan_box=1290,1134,1659,1280 size=700x277
2026-12-03 15:59:49 UTC  CROP  P16 P16_c01.jpg scan_box=839,1269,968,1392 size=700x667
2026-12-03 15:59:49 UTC  CROP  P17 P17_c01.jpg scan_box=506,1392,898,1507 size=700x205
2026-12-03 15:59:49 UTC  CROP  P18 P18_c01.jpg scan_box=244,1502,548,1617 size=700x265
2026-12-03 15:59:50 UTC  CROP  P19 P19_c01.jpg scan_box=1324,1396,1484,1517 size=700x529
2026-12-03 15:59:50 UTC  CROP  P22 P22_c01.jpg scan_box=509,1910,607,2014 size=660x700 on=G03
2026-12-03 15:59:50 UTC  CROP  P23 P23_c01.jpg scan_box=538,2298,659,2348 size=700x289
2026-12-03 16:00:44 UTC  CROP  P04 P04_c02.jpg scan_box=248,478,644,564 size=700x152
2026-12-03 16:00:44 UTC  CROP  P22 P22_c02.jpg scan_box=385,1857,600,2024 size=700x544 on=G03
2026-12-03 16:00:45 UTC  CROP  X01 X01_c01.jpg scan_box=240,1190,440,1317 size=700x444 on=G02
2026-12-03 16:02:16 UTC  READINGS  places=12 letters=12 seen_sha256=8810a0f90c9f389a8ad17fa7307951fb2a2e9b4d3712ab3a052bbce1f0e86be4
2026-12-03 16:06:06 UTC  CROP  X01 X01_c01.jpg scan_box=386,1867,476,1923 size=700x436 on=G03
2026-12-03 16:07:24 UTC  APPLY  places=12 changed=12 page_sha256=0aabde047b23ade04c06136fa367026b9e73bb5866c313a6b13a1df2acd0c0c3 answers_sha256=810171af09510cd588c03a7cd4b05a19d65a7a8f25eb97d895912c88b8bca1d2 unknown_commands=0
2026-12-03 16:07:24 UTC  DONE  all conditions hold
2026-12-03 16:18:12 UTC  APPLY  places=12 changed=12 page_sha256=0aabde047b23ade04c06136fa367026b9e73bb5866c313a6b13a1df2acd0c0c3 answers_sha256=3b5d7ee19100f9f4e63c13ffcacbdd23db9c5ce48a40d4c3c92f9d4dfd1db97a unknown_commands=0
2026-12-03 16:18:12 UTC  DONE  all conditions hold
2026-12-03 16:18:13 UTC  DONE  all conditions hold
```
