# How the run worked: Q85_05_85_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_05_85_025

Page: cote 85, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:13 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=12
2026-12-02 11:41:32 UTC  CROP  P01 P01_c01.jpg scan_box=549,113,766,217 size=700x335
2026-12-02 11:41:32 UTC  CROP  P04 P04_c01.jpg scan_box=1036,523,1110,577 size=700x511
2026-12-02 11:41:32 UTC  CROP  P05 P05_c01.jpg scan_box=577,672,663,731 size=700x480
2026-12-02 11:41:32 UTC  CROP  P07 P07_c01.jpg scan_box=772,990,1181,1090 size=700x171
2026-12-02 11:41:33 UTC  CROP  P07 P07_c02.jpg scan_box=810,1081,1370,1168 size=700x109
2026-12-02 11:41:33 UTC  CROP  P12 P12_c01.jpg scan_box=818,2076,1094,2166 size=700x228
2026-12-02 11:42:01 UTC  READINGS  places=5 letters=10 seen_sha256=717e6fc94444952b3f5ec2b8fd485733faf0cecd695d3539a4762c9cb3c2369d
2026-12-02 11:42:50 UTC  CROP  P04 P04_c02.jpg scan_box=722,537,813,588 size=700x392
2026-12-02 11:42:50 UTC  CROP  P05 P05_c02.jpg scan_box=884,704,968,780 size=700x633
2026-12-02 11:44:43 UTC  APPLY  places=5 changed=3 page_sha256=802416ffa7ff142c8d0584764553496491e79177601b43e9960fba268529a886 answers_sha256=a5887c5f717ddaf15268e444bc29c5cae50e34b8c7a5151da84d15a4857c6a89 unknown_commands=0
2026-12-02 11:44:43 UTC  DONE  all conditions hold
2026-12-02 12:35:10 UTC  DONE  all conditions hold
```
