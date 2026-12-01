# How the run worked: FIXA89_77_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA89_77_158

Page: cote 77, scan 158. Written by tools/done.py from out/progress.log, 2026-12-01 15:16:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:14:15 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-01 15:14:41 UTC  CROP  P01 P01_c01.jpg scan_box=748,64,909,150 size=700x374
2026-12-01 15:14:41 UTC  CROP  P01 P01_c02.jpg scan_box=944,55,1120,155 size=700x398
2026-12-01 15:14:41 UTC  CROP  P01 P01_c03.jpg scan_box=1204,56,1363,154 size=700x431
2026-12-01 15:14:41 UTC  CROP  P02 P02_c01.jpg scan_box=729,383,946,490 size=700x345
2026-12-01 15:14:41 UTC  CROP  P02 P02_c02.jpg scan_box=1004,383,1208,503 size=700x412
2026-12-01 15:14:55 UTC  CROP  P02 P02_c03.jpg scan_box=854,404,919,483 size=576x700
2026-12-01 15:15:46 UTC  READINGS  places=2 letters=3 seen_sha256=71c9374ab8212151f5b2d5a06e4c7e6c888e52a6babcfaff40f3e4459e38591c
2026-12-01 15:16:35 UTC  APPLY  places=2 changed=2 page_sha256=8cd2539364a04215fe2ae0834902cee62c41e5f7e2bb246c986e4c24d3311279 answers_sha256=ff64d5b098e25fe7bf2edf2763d8bd8b58f50e199f410eefc978b8f6b29812b0 unknown_commands=0
2026-12-01 15:16:38 UTC  DONE  all conditions hold
```
