# How the run worked: Q63s_01_63_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63s_01_63_028

Page: cote 63, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:28 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=23
2026-12-02 15:52:09 UTC  CROP  P01 P01_c01.jpg scan_box=383,317,445,366 size=700x553
2026-12-02 15:52:09 UTC  CROP  P02 P02_c01.jpg scan_box=1366,331,1424,390 size=688x700
2026-12-02 15:52:10 UTC  CROP  P03 P03_c01.jpg scan_box=1473,334,1532,391 size=700x676
2026-12-02 15:52:10 UTC  CROP  P04 P04_c01.jpg scan_box=824,372,895,438 size=700x651
2026-12-02 15:52:10 UTC  CROP  P05 P05_c01.jpg scan_box=1093,386,1261,461 size=700x312
2026-12-02 15:52:10 UTC  CROP  P24 P24_c01.jpg scan_box=129,400,264,572 size=549x700 on=page.jpg
2026-12-02 15:52:10 UTC  CROP  X01 X01_c01.jpg scan_box=772,448,966,502 size=700x195 on=G01
2026-12-02 15:52:30 UTC  READINGS  places=5 letters=10 seen_sha256=e16b7024e532f225add08feb1266eae85edb9c22ee3ece3aa1eacb480b45713f
2026-12-02 15:53:08 UTC  APPLY  places=5 changed=0 page_sha256=94d1c6164f3ab5894f2a038756a8601e8b41099d90380f127aa6fe9cd86c2f41 answers_sha256=8e475a6cad083421c41b59408d8d41bb5f095a9fc326020c227b2c8927d40d3c unknown_commands=0
2026-12-02 15:53:08 UTC  DONE  all conditions hold
2026-12-02 16:01:49 UTC  DONE  all conditions hold
```
