# How the run worked: Q156x1_03_156-1_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_03_156-1_014

Page: cote 156-1, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:23 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=9
2026-12-03 15:35:56 UTC  CROP  P01 P01_c01.jpg scan_box=249,150,326,239 size=606x700
2026-12-03 15:35:56 UTC  CROP  P02 P02_c01.jpg scan_box=1403,172,1466,244 size=612x700
2026-12-03 15:35:56 UTC  CROP  P03 P03_c01.jpg scan_box=521,251,608,337 size=700x692
2026-12-03 15:35:57 UTC  CROP  P05 P05_c01.jpg scan_box=998,885,1425,1055 size=700x279
2026-12-03 15:35:57 UTC  CROP  P07 P07_c01.jpg scan_box=848,1445,1105,1553 size=700x294
2026-12-03 15:35:57 UTC  CROP  P09 P09_c01.jpg scan_box=1214,1853,1324,1933 size=700x509
2026-12-03 15:35:58 UTC  CROP  P10 P10_c01.jpg scan_box=1490,1849,1642,1937 size=700x405
2026-12-03 15:35:58 UTC  CROP  P11 P11_c01.jpg scan_box=406,2078,577,2169 size=700x373
2026-12-03 15:36:53 UTC  READINGS  places=8 letters=13 seen_sha256=ec8a43d8cc37e0e7312199227857586a7dade5fb1aefee107f97fd1cfc089fd0
2026-12-03 15:37:59 UTC  CROP  X01 X01_c01.jpg scan_box=1145,1316,1427,1410 size=700x233 on=G03
2026-12-03 15:37:59 UTC  CROP  P03 P03_c02.jpg scan_box=686,255,917,368 size=700x342
2026-12-03 15:38:59 UTC  APPLY  places=8 changed=7 page_sha256=cf8c608287b366b8bb6d72bea9ba25219f559ab425bba65a00e59c9c6105cdc2 answers_sha256=94134f0f566a45001df6d397bfd2b3f684949bf84cfe729684089ae40dfbe36d unknown_commands=0
2026-12-03 15:39:00 UTC  DONE  all conditions hold
```
