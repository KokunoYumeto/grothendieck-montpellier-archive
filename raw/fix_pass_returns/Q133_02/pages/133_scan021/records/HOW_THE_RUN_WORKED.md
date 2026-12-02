# How the run worked: Q133_02_133_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_02_133_021

Page: cote 133, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:16:17 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=14
2026-12-02 13:17:59 UTC  CROP  P01 P01_c01.jpg scan_box=418,29,805,142 size=700x204
2026-12-02 13:17:59 UTC  CROP  P02 P02_c01.jpg scan_box=1180,30,1672,176 size=700x208
2026-12-02 13:17:59 UTC  CROP  P02 P02_c02.jpg scan_box=360,165,865,310 size=700x201
2026-12-02 13:17:59 UTC  CROP  P02 P02_c03.jpg scan_box=864,161,1549,298 size=700x140
2026-12-02 13:17:59 UTC  CROP  P03 P03_c01.jpg scan_box=495,407,779,559 size=700x375
2026-12-02 13:17:59 UTC  CROP  P03 P03_c02.jpg scan_box=1195,391,1672,526 size=700x198
2026-12-02 13:18:00 UTC  CROP  P04 P04_c01.jpg scan_box=966,528,1315,656 size=700x257
2026-12-02 13:18:00 UTC  CROP  P07 P07_c01.jpg scan_box=754,929,1081,1116 size=700x400
2026-12-02 13:18:00 UTC  CROP  P09 P09_c01.jpg scan_box=965,1283,1214,1402 size=700x335
2026-12-02 13:18:00 UTC  CROP  P10 P10_c01.jpg scan_box=892,1463,1062,1542 size=700x325
2026-12-02 13:18:00 UTC  CROP  P11 P11_c01.jpg scan_box=1380,1464,1458,1558 size=581x700
2026-12-02 13:18:00 UTC  CROP  P12 P12_c01.jpg scan_box=292,1570,800,1675 size=700x145
2026-12-02 13:20:41 UTC  CROP  P09 P09_c02.jpg scan_box=542,1320,896,1440 size=700x237
2026-12-02 13:20:42 UTC  CROP  P04 P04_c02.jpg scan_box=644,531,934,671 size=700x338
2026-12-02 13:21:13 UTC  READINGS  places=9 letters=15 seen_sha256=dd8dfe1b6154842002af65a314e108f5a8226c8f902af9d9fdbb429cc19dc0f1
2026-12-02 13:24:26 UTC  APPLY  places=9 changed=4 page_sha256=7d9d350511ccdc9c4ede2d6a80f02a73e8d3f9a86e178d8c1749a46a1551fe5f answers_sha256=87a8e523cbfa78e93f0a8614b3aef454564eeccb813141fb226eb5a79c22992e unknown_commands=0
2026-12-02 13:24:26 UTC  DONE  all conditions hold
2026-12-02 13:26:42 UTC  APPLY  places=9 changed=4 page_sha256=410fd6dfc989fababb164a7253ca296dd7d85d0cb31f78dd856f41838dd2f88a answers_sha256=ff4edc835d2ab8e3ae844e7e5ed327395598450041ba5d42bd4aa756e62b9ab2 unknown_commands=0
2026-12-02 13:26:42 UTC  DONE  all conditions hold
2026-12-02 13:28:06 UTC  DONE  all conditions hold
```
