# How the run worked: Q63s_01_63_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63s_01_63_026

Page: cote 63, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 5 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:28 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=14
2026-12-02 15:47:04 UTC  CROP  P03 P03_c01.jpg scan_box=1177,685,1308,749 size=700x342
2026-12-02 15:47:04 UTC  CROP  P04 P04_c01.jpg scan_box=984,822,1188,887 size=700x223
2026-12-02 15:47:05 UTC  CROP  P05 P05_c01.jpg scan_box=321,896,448,962 size=700x364
2026-12-02 15:47:05 UTC  CROP  P09 P09_c01.jpg scan_box=863,1412,1001,1472 size=700x304
2026-12-02 15:47:05 UTC  CROP  P10 P10_c01.jpg scan_box=587,1470,908,1548 size=700x170
2026-12-02 15:47:05 UTC  CROP  P04 P04_c02.jpg scan_box=322,831,476,878 size=700x214 on=G02
2026-12-02 15:47:35 UTC  READINGS  places=5 letters=10 seen_sha256=2f16652fe9d2ca93aae22b99f7b9ff5d373209be9216b5d9d7f07c091a36b639
2026-12-02 15:48:29 UTC  CROP  P10 P10_c02.jpg scan_box=1441,1404,1559,1475 size=700x421 on=G04
2026-12-02 15:49:37 UTC  APPLY  places=5 changed=0 page_sha256=4d1605eac8efffdc2fc374cc4e4d7a32aadde09ef2ebd95c5dcd10d3775135fc answers_sha256=b6724b3d3deac9f3c1705b575ceae9dd4ec59157c7fc24fa036563152420fe9a unknown_commands=0
2026-12-02 15:49:37 UTC  DONE  all conditions hold
2026-12-02 16:01:49 UTC  DONE  all conditions hold
```
