# How the run worked: P70_08_70_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_08_70_099

Page: cote 70, scan 99. Written by tools/done.py from out/progress.log, 2026-12-02 08:21:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:01 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=6
2026-12-01 18:42:48 UTC  CROP  P01 P01_c01.jpg scan_box=699,33,1024,155 size=700x263
2026-12-01 18:42:49 UTC  CROP  P01 P01_c02.jpg scan_box=1197,43,1364,149 size=700x444
2026-12-01 18:42:49 UTC  CROP  P01 P01_c03.jpg scan_box=1149,186,1338,268 size=700x304
2026-12-01 18:42:50 UTC  CROP  P02 P02_c01.jpg scan_box=1126,637,1392,728 size=700x239
2026-12-01 18:42:50 UTC  CROP  P02 P02_c02.jpg scan_box=901,827,1056,912 size=700x384
2026-12-01 18:42:51 UTC  CROP  P03 P03_c01.jpg scan_box=568,1166,977,1270 size=700x178
2026-12-01 18:42:51 UTC  CROP  P04 P04_c01.jpg scan_box=939,1360,1088,1442 size=700x385
2026-12-01 18:42:52 UTC  CROP  P05 P05_c01.jpg scan_box=787,1527,1010,1629 size=700x320
2026-12-01 18:42:53 UTC  CROP  P06 P06_c01.jpg scan_box=801,1672,1283,1795 size=700x179
2026-12-01 18:43:29 UTC  READINGS  places=6 letters=12 seen_sha256=0332b9c502099495332066308ce56bb46d9389a1d11a66328d6ee1093d6f20f0
2026-12-02 08:05:30 UTC  APPLY  places=6 changed=3 page_sha256=4cb2c3c217e64e8a3555f8f477645a8d449ed1ffa803eb6329aabd6c4e63d08a answers_sha256=04a59a1d3298a547bd095e8d9c9b373afe355eebd8572243f7fa2bad1251e752 unknown_commands=0
2026-12-02 08:05:30 UTC  DONE  all conditions hold
2026-12-02 08:21:37 UTC  DONE  all conditions hold
```
