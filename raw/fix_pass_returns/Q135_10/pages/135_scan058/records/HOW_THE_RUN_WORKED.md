# How the run worked: Q135_10_135_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_10_135_058

Page: cote 135, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 19:36:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:23:56 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=20
2026-12-02 19:25:10 UTC  CROP  P01 P01_c01.jpg scan_box=322,20,383,72 size=700x597
2026-12-02 19:25:10 UTC  CROP  P02 P02_c01.jpg scan_box=611,340,837,414 size=700x229
2026-12-02 19:25:11 UTC  CROP  P03 P03_c01.jpg scan_box=598,641,930,893 size=700x531 on=page.jpg
2026-12-02 19:25:11 UTC  CROP  P04 P04_c01.jpg scan_box=968,990,1088,1070 size=700x467
2026-12-02 19:25:12 UTC  CROP  P10 P10_c01.jpg scan_box=1310,1506,1502,1581 size=700x273
2026-12-02 19:25:12 UTC  CROP  P19 P19_c01.jpg scan_box=1525,2121,1637,2192 size=700x444
2026-12-02 19:26:09 UTC  READINGS  places=6 letters=11 seen_sha256=e1ab926d2a1f8a4fa9c0584cdd05caf5fd191eaa01374bd7b78bedf69cf4b0c1
2026-12-02 19:27:27 UTC  CROP  X01 X01_c01.jpg scan_box=658,75,743,163 size=676x700 on=page.jpg
2026-12-02 19:27:27 UTC  CROP  P11 P11_c01.jpg scan_box=1425,1573,1667,1661 size=700x255
2026-12-02 19:27:27 UTC  CROP  P10 P10_c02.jpg scan_box=467,989,560,1062 size=700x549 on=G04
2026-12-02 19:29:45 UTC  APPLY  places=6 changed=3 page_sha256=021a0df3ea1735caf6c12a39c72f0342f5a366ee9d4ecf4e6ff37303d8617672 answers_sha256=c18663e22126938a55208e99c921d0c87aa43549983f02eea384afbfb78fa92f unknown_commands=0
2026-12-02 19:29:45 UTC  DONE  all conditions hold
2026-12-02 19:36:55 UTC  DONE  all conditions hold
```
