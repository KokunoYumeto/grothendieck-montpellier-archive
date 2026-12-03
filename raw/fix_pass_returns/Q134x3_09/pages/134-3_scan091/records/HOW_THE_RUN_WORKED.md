# How the run worked: Q134x3_09_134-3_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_09_134-3_091

Page: cote 134-3, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:04 UTC  PLACES  places=4 pictures=8 his=0 placed_by_map=20
2026-12-03 15:59:09 UTC  CROP  P02 P02_c01.jpg scan_box=670,346,947,415 size=700x174
2026-12-03 15:59:09 UTC  CROP  P08 P08_c01.jpg scan_box=1244,773,1407,844 size=700x305
2026-12-03 15:59:09 UTC  CROP  P09 P09_c01.jpg scan_box=425,937,616,997 size=700x220
2026-12-03 15:59:09 UTC  CROP  P10 P10_c01.jpg scan_box=226,999,306,1066 size=700x586
2026-12-03 15:59:09 UTC  CROP  X01 X01_c01.jpg scan_box=738,244,824,313 size=700x562 on=G01
2026-12-03 15:59:10 UTC  CROP  X02 X02_c01.jpg scan_box=1283,1837,1385,1913 size=700x522 on=G07
2026-12-03 16:00:40 UTC  READINGS  places=4 letters=4 seen_sha256=67b4dcbd69cad3c1a5acb1068651ac854e62ff850540c051c8b3c999c4ae9635
2026-12-03 16:02:43 UTC  APPLY  places=4 changed=7 page_sha256=34d79a4d616e3fa9da5505bf3f8ef7119ef063802306686739b8fb97fa49ea38 answers_sha256=f2ba8f2ae9b8a054e2fd437e4d7dac5f33904e2b541257b015b6fee2e22e4341 unknown_commands=0
2026-12-03 16:02:43 UTC  DONE  all conditions hold
```
