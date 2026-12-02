# How the run worked: Q93_29_93_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_29_93_108

Page: cote 93, scan 108. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:00:37 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=14
2026-12-02 09:01:30 UTC  CROP  P01 P01_c01.jpg scan_box=812,21,1133,93 size=700x157
2026-12-02 09:01:30 UTC  CROP  P03 P03_c01.jpg scan_box=652,157,864,278 size=700x400
2026-12-02 09:01:30 UTC  CROP  P06 P06_c01.jpg scan_box=286,427,476,495 size=700x251 on=G02
2026-12-02 09:01:31 UTC  CROP  P08 P08_c01.jpg scan_box=638,424,861,487 size=700x198 on=G02
2026-12-02 09:01:31 UTC  CROP  P09 P09_c01.jpg scan_box=1063,292,1442,365 size=700x135
2026-12-02 09:01:31 UTC  CROP  P09 P09_c02.jpg scan_box=1123,353,1437,423 size=700x156
2026-12-02 09:01:31 UTC  CROP  P10 P10_c01.jpg scan_box=1013,501,1118,580 size=700x527
2026-12-02 09:01:31 UTC  CROP  P12 P12_c01.jpg scan_box=1104,668,1468,743 size=700x144
2026-12-02 09:01:31 UTC  CROP  P13 P13_c01.jpg scan_box=302,872,564,965 size=700x248
2026-12-02 09:02:58 UTC  READINGS  places=8 letters=16 seen_sha256=dfc4322b683050c829f0ec3d8adb0d85c463ed629dc790524ca3cdffebde2497
2026-12-02 09:04:05 UTC  CROP  X01 X01_c01.jpg scan_box=473,419,639,497 size=700x329 on=G02
2026-12-02 09:04:59 UTC  APPLY  places=8 changed=4 page_sha256=782b2fdfba618cf505ec936b3040783da9e223465150ed6598a11cb5111edf23 answers_sha256=ec9e0a4ccd113e17c298ca42722457d6245f74ea28a20fe08b111f742c1d3c81 unknown_commands=0
2026-12-02 09:04:59 UTC  DONE  all conditions hold
2026-12-02 09:48:11 UTC  DONE  all conditions hold
```
