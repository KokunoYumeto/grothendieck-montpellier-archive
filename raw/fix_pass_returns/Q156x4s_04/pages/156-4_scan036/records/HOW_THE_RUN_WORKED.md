# How the run worked: Q156x4s_04_156-4_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_04_156-4_036

Page: cote 156-4, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:37:18 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=17
2026-12-02 15:38:32 UTC  CROP  P01 P01_c01.jpg scan_box=228,61,634,156 size=700x164
2026-12-02 15:38:32 UTC  CROP  P02 P02_c01.jpg scan_box=1177,132,1611,245 size=700x182
2026-12-02 15:38:33 UTC  CROP  P03 P03_c01.jpg scan_box=301,218,381,334 size=483x700
2026-12-02 15:38:33 UTC  CROP  P05 P05_c01.jpg scan_box=906,273,1182,401 size=700x325
2026-12-02 15:38:34 UTC  CROP  P07 P07_c01.jpg scan_box=223,687,680,769 size=700x126
2026-12-02 15:38:34 UTC  CROP  P09 P09_c01.jpg scan_box=519,834,733,917 size=700x271
2026-12-02 15:38:34 UTC  CROP  P13 P13_c01.jpg scan_box=1245,1713,1427,1817 size=700x400
2026-12-02 15:38:35 UTC  CROP  P18 P18_c01.jpg scan_box=30,1045,193,1204 size=700x683 on=G03
2026-12-02 15:38:35 UTC  CROP  P19 P19_c01.jpg scan_box=8,1595,450,2070 size=651x700 on=G04
2026-12-02 15:38:36 UTC  CROP  P10 P10_c01.jpg scan_box=1343,890,1485,973 size=700x409 on=G03
2026-12-02 15:38:36 UTC  CROP  P19 P19_c02.jpg scan_box=219,1476,612,1706 size=700x410 on=G04
2026-12-02 15:40:40 UTC  READINGS  places=9 letters=9 seen_sha256=51b05786414a988a6f0510ecedc2b40fc2f19665c3c737092edbf3d5c2b279a2
2026-12-02 15:43:10 UTC  APPLY  places=9 changed=4 page_sha256=e6e2f051fe16e0628f7dd1e1f2b0924b0a8fe5e01dba5c8c74041eb31b71d523 answers_sha256=9cb3fa1890e939474cdb00a24634ff85a387bb501a9d4684532fbc7d64a8d386 unknown_commands=0
2026-12-02 15:43:10 UTC  DONE  all conditions hold
```
