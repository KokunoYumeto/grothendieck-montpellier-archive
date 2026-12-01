# How the run worked: N34_04_34_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_04_34_055

Page: cote 34, scan 55. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:40:58 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=10
2026-12-01 17:41:33 UTC  CROP  P02 P02_c01.jpg scan_box=1141,131,1295,189 size=700x264
2026-12-01 17:41:34 UTC  CROP  P03 P03_c01.jpg scan_box=1092,198,1178,274 size=700x619
2026-12-01 17:41:35 UTC  CROP  P03 P03_c02.jpg scan_box=1290,197,1442,280 size=700x382
2026-12-01 17:41:35 UTC  CROP  P05 P05_c01.jpg scan_box=727,282,812,351 size=700x568
2026-12-01 17:41:37 UTC  CROP  P06 P06_c01.jpg scan_box=244,372,484,453 size=700x236
2026-12-01 17:41:38 UTC  CROP  P09 P09_c01.jpg scan_box=472,471,726,568 size=700x267
2026-12-01 17:41:39 UTC  CROP  P22 P22_c01.jpg scan_box=694,1241,891,1315 size=700x263
2026-12-01 17:41:39 UTC  CROP  P25 P25_c01.jpg scan_box=873,1313,1299,1390 size=700x127
2026-12-01 17:41:41 UTC  CROP  P35 P35_c01.jpg scan_box=1073,1911,1349,1986 size=700x190
2026-12-01 17:42:25 UTC  READINGS  places=8 letters=12 seen_sha256=8c09b9b2d5b31a5a439bfa0a4c0e7dc44309dabe083a0632607e33988380376b
2026-12-01 17:42:53 UTC  CROP  P25 P25_c02.jpg scan_box=1121,1318,1254,1387 size=700x363
2026-12-01 17:42:54 UTC  CROP  P22 P22_c02.jpg scan_box=703,1242,763,1314 size=583x700
2026-12-01 17:44:15 UTC  APPLY  places=8 changed=8 page_sha256=9d2d315aa866e2114ce2d6ddaee83c3dd91d6e497acb24303d8b107b8c797fcb answers_sha256=38e3546b831a4fb0d3872c538b3268bd3ea9389a99204f3bec4a9282c88e60c1 unknown_commands=0
2026-12-01 17:44:16 UTC  DONE  all conditions hold
2026-12-01 18:05:39 UTC  DONE  all conditions hold
```
