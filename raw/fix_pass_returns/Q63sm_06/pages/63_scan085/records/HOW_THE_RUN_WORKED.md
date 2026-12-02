# How the run worked: Q63sm_06_63_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63sm_06_63_085

Page: cote 63, scan 85. Written by tools/done.py from out/progress.log, 2026-12-02 15:47:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:48 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=9
2026-12-02 15:45:28 UTC  CROP  P01 P01_c01.jpg scan_box=317,331,369,379 size=700x646
2026-12-02 15:45:29 UTC  CROP  P02 P02_c01.jpg scan_box=632,496,847,553 size=700x186
2026-12-02 15:45:29 UTC  CROP  P12 P12_c01.jpg scan_box=194,997,393,1177 size=700x633 on=page.jpg
2026-12-02 15:45:30 UTC  CROP  P13 P13_c01.jpg scan_box=255,502,393,663 size=600x700 on=page.jpg
2026-12-02 15:46:02 UTC  READINGS  places=4 letters=7 seen_sha256=786fecec128b2ffdcdca5545a89fa7fab020eb1a4a7fd1d6bb3c805ca10a2a86
2026-12-02 15:46:41 UTC  CROP  P02 P02_c02.jpg scan_box=410,499,572,552 size=700x229
2026-12-02 15:46:41 UTC  CROP  P09 P09_c01.jpg scan_box=1091,1259,1296,1304 size=700x154
2026-12-02 15:46:58 UTC  CROP  P02 P02_c03.jpg scan_box=700,453,941,548 size=700x276
2026-12-02 15:47:35 UTC  APPLY  places=4 changed=1 page_sha256=56a2334cc27e8e7cfdcbb535995f341808b436f943f5d7ba78d61a27d333bd51 answers_sha256=4da3f5a616ae05df3cd0472036a9d0780c0a316d388fb6fcf2a94612656105b4 unknown_commands=0
2026-12-02 15:47:36 UTC  DONE  all conditions hold
```
