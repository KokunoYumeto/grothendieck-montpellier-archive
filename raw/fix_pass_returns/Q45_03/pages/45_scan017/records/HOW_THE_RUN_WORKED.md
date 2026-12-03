# How the run worked: Q45_03_45_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_03_45_017

Page: cote 45, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 15:07:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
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
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:06:00 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=7
2026-12-03 15:06:38 UTC  CROP  P01 P01_c01.jpg scan_box=170,95,297,169 size=700x408
2026-12-03 15:06:39 UTC  CROP  P02 P02_c01.jpg scan_box=167,170,423,364 size=700x530
2026-12-03 15:06:39 UTC  CROP  P03 P03_c01.jpg scan_box=58,408,282,538 size=700x406
2026-12-03 15:06:39 UTC  CROP  P04 P04_c01.jpg scan_box=681,432,803,494 size=700x356
2026-12-03 15:06:39 UTC  CROP  P05 P05_c01.jpg scan_box=424,595,656,669 size=700x223
2026-12-03 15:06:39 UTC  CROP  P06 P06_c01.jpg scan_box=342,766,462,828 size=700x362
2026-12-03 15:06:55 UTC  READINGS  places=6 letters=11 seen_sha256=5864d5e553ac0d94f8ab31902d2d07269b4e125569791544a1a21ad005cdf16b
2026-12-03 15:07:48 UTC  APPLY  places=6 changed=3 page_sha256=af02a94672d1e564d90477798460668651d6b438bc8d788b3c6d85031d1e4239 answers_sha256=3173af66be340936027bbb7185feaf11ec94627f34860b714dea03d5bab00ec2 unknown_commands=0
2026-12-03 15:07:49 UTC  DONE  all conditions hold
```
