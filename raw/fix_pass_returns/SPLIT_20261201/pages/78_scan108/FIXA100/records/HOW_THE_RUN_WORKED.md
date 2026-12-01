# How the run worked: FIXA100_78_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA100_78_108

Page: cote 78, scan 108. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 4 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:15:59 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=4
2026-12-01 15:16:16 UTC  CROP  P02 P02_c01.jpg scan_box=1064,50,1259,167 size=700x420
2026-12-01 15:16:16 UTC  CROP  P05 P05_c01.jpg scan_box=1417,331,1681,507 size=700x467 on=page.jpg
2026-12-01 15:16:36 UTC  CROP  P05 P05_c02.jpg scan_box=1497,147,1665,284 size=700x571 on=page.jpg
2026-12-01 15:16:39 UTC  READINGS  places=4 letters=6 seen_sha256=a238817c27d06631ecb38205bda9ea0b488dfa96998c190341a6e0d361e88499
2026-12-01 15:16:52 UTC  APPLY  places=4 changed=0 page_sha256=8ed75714c027d9d2b802bf6a78c1da5746fad120b7e07b3175096739653203b4 answers_sha256=dba48286efe8c595df4fc23e598bdf6456758c4bd89663263fa1a0dccfc7ca04 unknown_commands=0
2026-12-01 15:16:53 UTC  DONE  all conditions hold
2026-12-01 15:45:56 UTC  DONE  all conditions hold
2026-12-01 15:48:51 UTC  DONE  all conditions hold
```
