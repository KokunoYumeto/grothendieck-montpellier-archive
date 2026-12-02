# How the run worked: Q83_03_83_194

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_03_83_194

Page: cote 83, scan 194. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:06 UTC.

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
| a letter | 8 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:36:29 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=16
2026-12-02 19:37:44 UTC  CROP  P01 P01_c01.jpg scan_box=666,60,1112,215 size=700x243
2026-12-02 19:37:45 UTC  CROP  P02 P02_c01.jpg scan_box=236,199,631,307 size=700x191
2026-12-02 19:37:46 UTC  CROP  P04 P04_c01.jpg scan_box=1410,174,1654,313 size=700x399
2026-12-02 19:37:46 UTC  CROP  P05 P05_c01.jpg scan_box=1433,407,1650,507 size=700x323
2026-12-02 19:37:47 UTC  CROP  P09 P09_c01.jpg scan_box=209,1006,564,1107 size=700x199
2026-12-02 19:37:48 UTC  CROP  P11 P11_c01.jpg scan_box=1375,943,1540,1022 size=700x335
2026-12-02 19:37:48 UTC  CROP  P12 P12_c01.jpg scan_box=193,1077,553,1208 size=700x255
2026-12-02 19:37:49 UTC  CROP  P13 P13_c01.jpg scan_box=656,1402,938,1512 size=700x273
2026-12-02 19:37:50 UTC  CROP  P15 P15_c01.jpg scan_box=1307,1443,1446,1543 size=700x504
2026-12-02 19:39:42 UTC  CROP  X01 X01_c01.jpg scan_box=418,645,680,769 size=700x331 on=G02
2026-12-02 19:39:42 UTC  CROP  P16 P16_c01.jpg scan_box=656,1730,865,1803 size=700x244 on=G03
2026-12-02 19:40:02 UTC  READINGS  places=9 letters=18 seen_sha256=934c906434bb6d5368cc9945fbdaa5dc3f36705f1643762755a300610239dab9
2026-12-02 19:42:06 UTC  APPLY  places=9 changed=3 page_sha256=a6f935f51e16f53ee12f56068ffa5b4a8c2616a6b71bee4f601a0d25685d07f7 answers_sha256=dae89e15e0f01a05ab3d144693ce4a789a01d141ce856fd63bc7dce64a303e16 unknown_commands=0
2026-12-02 19:42:06 UTC  DONE  all conditions hold
```
