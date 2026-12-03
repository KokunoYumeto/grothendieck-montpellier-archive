# How the run worked: Q57_29_57_162

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_29_57_162

Page: cote 57, scan 162. Written by tools/done.py from out/progress.log, 2026-12-03 14:58:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 2 |

Changed without a close-up: P01 (none (G01 x0.80)), P02 (none (G01 x0.80)).

## The log

```
2026-12-03 14:51:24 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=9
2026-12-03 14:52:19 UTC  CROP  P03 P03_c01.jpg scan_box=1326,174,1693,257 size=700x158
2026-12-03 14:52:19 UTC  CROP  P04 P04_c01.jpg scan_box=887,289,1048,420 size=700x570
2026-12-03 14:52:20 UTC  CROP  P05 P05_c01.jpg scan_box=27,440,286,623 size=700x495 on=G02
2026-12-03 14:52:20 UTC  CROP  P05 P05_c02.jpg scan_box=1320,442,1557,518 size=700x224
2026-12-03 14:52:20 UTC  CROP  P06 P06_c01.jpg scan_box=634,492,795,596 size=700x452
2026-12-03 14:52:20 UTC  CROP  P07 P07_c01.jpg scan_box=941,507,1432,560 size=700x76
2026-12-03 14:52:20 UTC  CROP  P07 P07_c02.jpg scan_box=1432,507,1756,562 size=700x119
2026-12-03 14:52:21 UTC  CROP  P08 P08_c01.jpg scan_box=378,613,522,669 size=700x272
2026-12-03 14:52:21 UTC  CROP  P09 P09_c01.jpg scan_box=1015,561,1515,672 size=700x155
2026-12-03 14:52:21 UTC  CROP  P10 P10_c01.jpg scan_box=21,363,354,747 size=607x700 on=G02
2026-12-03 14:52:21 UTC  CROP  P10 P10_c02.jpg scan_box=1463,413,1790,551 size=700x295 on=G02
2026-12-03 14:53:56 UTC  CROP  P05 P05_c03.jpg scan_box=497,439,1022,511 size=700x96 on=G02
2026-12-03 14:54:31 UTC  READINGS  places=10 letters=19 seen_sha256=14b3003e5f38630f560c2005097fd8374c5f98962f79a1586b941411072e7607
2026-12-03 14:55:52 UTC  CROP  P06 P06_c02.jpg scan_box=530,513,630,587 size=700x518
2026-12-03 14:58:57 UTC  APPLY  places=10 changed=11 page_sha256=d7ddff80cf1f3064d25bbafe9cc341355549e0461b677fc5ab7335203ea59827 answers_sha256=636d7c14756166ca167522a530fcb37c3b2c732c88e4f1f1e0d8f809a2b72ec8 unknown_commands=0
2026-12-03 14:58:57 UTC  DONE  all conditions hold
```
