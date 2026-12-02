# How the run worked: Q156x5sx_01_156-5_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5sx_01_156-5_049

Page: cote 156-5, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 16:31:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| a letter | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:02:07 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 16:02:39 UTC  CROP  P15 P15_c01.jpg scan_box=1093,1491,1285,1580 size=700x324
2026-12-02 16:02:39 UTC  CROP  P15 P15_c02.jpg scan_box=1336,1436,1493,1520 size=700x375
2026-12-02 16:02:39 UTC  CROP  P15 P15_c03.jpg scan_box=603,1479,808,1569 size=700x307
2026-12-02 16:02:39 UTC  CROP  X01 X01_c01.jpg scan_box=419,1254,515,1313 size=700x430 on=G01
2026-12-02 16:03:03 UTC  READINGS  places=1 letters=2 seen_sha256=ecdc34a27813f041f3d6026421eb3feabfc208892932dc26965b0194a95b4c42
2026-12-02 16:05:20 UTC  CROP  X02 X02_c01.jpg scan_box=1340,1020,1648,1133 size=700x257 on=page.jpg
2026-12-02 16:25:16 UTC  APPLY  places=1 changed=2 page_sha256=a6057303d1dddf915201ebe3ba17445a5fe3e39040091bcbbbdf67cc07ab629d answers_sha256=0c6dd59c59043aed12c713dd4b57e32b8af489da7055f27ae7f4ff4becb9dfcc unknown_commands=0
2026-12-02 16:25:16 UTC  DONE  all conditions hold
2026-12-02 16:31:02 UTC  DONE  all conditions hold
```
