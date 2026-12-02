# How the run worked: Q138_05_138_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_05_138_027

Page: cote 138, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:55 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=28
2026-12-02 12:48:52 UTC  CROP  P01 P01_c01.jpg scan_box=653,83,793,188 size=700x525
2026-12-02 12:48:53 UTC  CROP  P09 P09_c01.jpg scan_box=1128,376,1305,503 size=700x502
2026-12-02 12:48:53 UTC  CROP  P11 P11_c01.jpg scan_box=266,577,862,696 size=700x140
2026-12-02 12:48:53 UTC  CROP  P11 P11_c02.jpg scan_box=855,573,1375,698 size=700x168
2026-12-02 12:48:54 UTC  CROP  P11 P11_c03.jpg scan_box=1357,580,1622,691 size=700x293
2026-12-02 12:48:54 UTC  CROP  P13 P13_c01.jpg scan_box=1329,786,1446,860 size=700x443
2026-12-02 12:48:54 UTC  CROP  P20 P20_c01.jpg scan_box=1179,1035,1276,1118 size=700x599
2026-12-02 12:48:55 UTC  CROP  P21 P21_c01.jpg scan_box=1527,1059,1623,1151 size=700x671
2026-12-02 12:48:55 UTC  CROP  P22 P22_c01.jpg scan_box=269,1115,589,1200 size=700x186
2026-12-02 12:48:55 UTC  CROP  P24 P24_c01.jpg scan_box=1138,1286,1374,1379 size=700x276
2026-12-02 12:48:55 UTC  CROP  P25 P25_c01.jpg scan_box=515,1415,839,1570 size=700x335
2026-12-02 12:48:56 UTC  CROP  P25 P25_c02.jpg scan_box=848,1472,1091,1599 size=700x366
2026-12-02 12:48:56 UTC  CROP  P25 P25_c03.jpg scan_box=1088,1490,1525,1707 size=700x348
2026-12-02 12:48:56 UTC  CROP  P25 P25_c04.jpg scan_box=778,1681,1517,1854 size=700x164
2026-12-02 12:48:56 UTC  CROP  P26 P26_c01.jpg scan_box=465,1871,630,1968 size=700x412
2026-12-02 12:48:56 UTC  CROP  P28 P28_c01.jpg scan_box=737,2229,1161,2350 size=700x200
2026-12-02 12:48:57 UTC  CROP  P28 P28_c02.jpg scan_box=399,2247,488,2339 size=677x700
2026-12-02 12:50:38 UTC  CROP  P11 P11_c04.jpg scan_box=814,629,965,694 size=700x301
2026-12-02 12:51:21 UTC  READINGS  places=15 letters=24 seen_sha256=405f4a13da4dc04232152ccc35f0f7a5b6bc8409caac315c06c5be1baff3c7db
2026-12-02 12:53:11 UTC  CROP  P04 P04_c01.jpg scan_box=1366,207,1515,312 size=700x493
2026-12-02 12:53:11 UTC  CROP  P05 P05_c01.jpg scan_box=863,297,1031,403 size=700x442
2026-12-02 12:53:11 UTC  CROP  P07 P07_c01.jpg scan_box=712,393,871,506 size=700x497
2026-12-02 12:53:11 UTC  CROP  P10 P10_c01.jpg scan_box=1092,523,1241,611 size=700x413
2026-12-02 12:54:37 UTC  APPLY  places=15 changed=11 page_sha256=3db52021602a97902ce39205526979bd04ff70638d8dddd49cdcf81777e51ece answers_sha256=ef5fc0cda97f7c682675d5ecd6936572ec84149235b8977a6b9d58ef42af62bf unknown_commands=0
2026-12-02 12:54:37 UTC  DONE  all conditions hold
2026-12-02 13:17:05 UTC  DONE  all conditions hold
2026-12-02 13:18:49 UTC  DONE  all conditions hold
```
