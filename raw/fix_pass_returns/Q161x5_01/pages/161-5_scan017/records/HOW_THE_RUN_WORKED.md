# How the run worked: Q161x5_01_161-5_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x5_01_161-5_017

Page: cote 161-5, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:31:23 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=8
2026-12-02 19:32:05 UTC  CROP  P01 P01_c01.jpg scan_box=641,366,706,408 size=700x452
2026-12-02 19:32:06 UTC  CROP  P01 P01_c02.jpg scan_box=477,408,558,454 size=700x398
2026-12-02 19:32:07 UTC  CROP  P02 P02_c01.jpg scan_box=103,462,156,504 size=700x555
2026-12-02 19:32:08 UTC  CROP  P03 P03_c01.jpg scan_box=548,535,601,577 size=700x555
2026-12-02 19:32:09 UTC  CROP  P04 P04_c01.jpg scan_box=463,623,546,666 size=700x363
2026-12-02 19:32:10 UTC  CROP  P05 P05_c01.jpg scan_box=138,911,245,946 size=700x229
2026-12-02 19:32:10 UTC  CROP  P06 P06_c01.jpg scan_box=811,1095,974,1135 size=700x172
2026-12-02 19:32:12 UTC  CROP  P07 P07_c01.jpg scan_box=643,1156,748,1192 size=700x240
2026-12-02 19:32:13 UTC  CROP  P08 P08_c01.jpg scan_box=456,1230,519,1265 size=700x389
2026-12-02 19:32:13 UTC  CROP  P09 P09_c01.jpg scan_box=973,565,1170,625 size=700x213 on=G02
2026-12-02 19:32:14 UTC  CROP  P09 P09_c02.jpg scan_box=928,592,1170,760 size=700x486 on=G02
2026-12-02 19:32:53 UTC  READINGS  places=9 letters=18 seen_sha256=623e3aaa79d066381806f20213cbf41452c55477069be0fec2ae22416d3ba3d7
2026-12-02 19:33:32 UTC  CROP  X01 X01_c01.jpg scan_box=122,1010,604,1064 size=700x78 on=page.jpg
2026-12-02 19:34:16 UTC  APPLY  places=9 changed=1 page_sha256=de53c8cfd372067553452538c7395cd995cd8104a0430c5d71b79219b86902a8 answers_sha256=61d74b9565818f718a46c65d3540530f96579f94466956c1d9907f5a817bc173 unknown_commands=0
2026-12-02 19:34:17 UTC  DONE  all conditions hold
2026-12-02 19:42:55 UTC  DONE  all conditions hold
```
