# How the run worked: Q119_01_119_244

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_01_119_244

Page: cote 119, scan 244. Written by tools/done.py from out/progress.log, 2026-12-02 19:44:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:35:35 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=8
2026-12-02 19:36:08 UTC  CROP  P01 P01_c01.jpg scan_box=940,526,997,577 size=700x626
2026-12-02 19:36:08 UTC  CROP  P02 P02_c01.jpg scan_box=787,770,851,826 size=700x612
2026-12-02 19:36:09 UTC  CROP  P03 P03_c01.jpg scan_box=1488,1094,1608,1136 size=700x245
2026-12-02 19:36:10 UTC  CROP  P04 P04_c01.jpg scan_box=542,1195,608,1251 size=700x594
2026-12-02 19:36:11 UTC  CROP  P05 P05_c01.jpg scan_box=1025,1195,1096,1245 size=700x493
2026-12-02 19:36:12 UTC  CROP  P06 P06_c01.jpg scan_box=1287,1234,1366,1295 size=700x541
2026-12-02 19:36:13 UTC  CROP  P08 P08_c01.jpg scan_box=761,1498,809,1554 size=600x700
2026-12-02 19:37:01 UTC  READINGS  places=6 letters=12 seen_sha256=9e7df1276cc8daa60c87a205055c6808acbfd4719b9f19e9129ae885a004ea41
2026-12-02 19:38:55 UTC  APPLY  places=6 changed=3 page_sha256=22da042bde599b440c924085ec9980b5f34be796f3a900b7e83a03395fa6f6db answers_sha256=6976221a9c3855c5e5b446eee2a2836afd3193b73aead75e32963f77dcbfdeac unknown_commands=0
2026-12-02 19:38:56 UTC  DONE  all conditions hold
2026-12-02 19:44:32 UTC  DONE  all conditions hold
```
