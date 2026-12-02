# How the run worked: Q12s_05_12_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_05_12_083

Page: cote 12, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 15:59:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:00 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=10
2026-12-02 15:56:54 UTC  CROP  P02 P02_c01.jpg scan_box=337,385,947,447 size=700x71
2026-12-02 15:56:54 UTC  CROP  P03 P03_c01.jpg scan_box=871,685,1214,745 size=700x122
2026-12-02 15:56:54 UTC  CROP  P04 P04_c01.jpg scan_box=509,893,835,958 size=700x140
2026-12-02 15:56:54 UTC  CROP  P06 P06_c01.jpg scan_box=1261,1038,1688,1093 size=700x90
2026-12-02 15:56:54 UTC  CROP  P09 P09_c01.jpg scan_box=914,1383,1078,1447 size=700x273
2026-12-02 15:56:54 UTC  CROP  P09 P09_c02.jpg scan_box=1149,1460,1315,1515 size=700x232
2026-12-02 15:56:55 UTC  CROP  P10 P10_c01.jpg scan_box=667,1611,848,1681 size=700x271
2026-12-02 15:56:55 UTC  CROP  P10 P10_c02.jpg scan_box=1405,1821,1610,1880 size=700x201
2026-12-02 15:57:56 UTC  READINGS  places=6 letters=7 seen_sha256=712f4089018eef9fb88d0739198d6869dcdc3785fd04a27945c55a05cbf7c415
2026-12-02 15:59:45 UTC  APPLY  places=6 changed=1 page_sha256=cc806b61efe61c142c9c8b39969b34fac074743f1b7d822ce243f2a662ce4a8e answers_sha256=a05bd22a25d48f47429d87287588c6a8744a3f89044e8d60625b92857982a685 unknown_commands=0
2026-12-02 15:59:45 UTC  DONE  all conditions hold
```
