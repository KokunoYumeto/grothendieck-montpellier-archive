# How the run worked: R70_01_70_017

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R70_01_70_017

Page: cote 70, scan 17. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:47:36 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=9
2026-12-01 17:48:03 UTC  CROP  P01 P01_c01.jpg scan_box=733,47,878,164 size=700x565
2026-12-01 17:48:03 UTC  CROP  P01 P01_c02.jpg scan_box=1399,44,1612,122 size=700x256
2026-12-01 17:48:04 UTC  CROP  P02 P02_c01.jpg scan_box=326,162,614,315 size=700x372
2026-12-01 17:48:04 UTC  CROP  P03 P03_c01.jpg scan_box=336,348,415,456 size=512x700
2026-12-01 17:48:04 UTC  CROP  P03 P03_c02.jpg scan_box=872,793,1127,872 size=700x217
2026-12-01 17:48:04 UTC  CROP  P04 P04_c01.jpg scan_box=350,932,647,1016 size=700x198
2026-12-01 17:48:05 UTC  CROP  P04 P04_c02.jpg scan_box=904,934,1078,1057 size=700x495
2026-12-01 17:48:05 UTC  CROP  P07 P07_c01.jpg scan_box=239,1194,664,1279 size=700x140
2026-12-01 17:48:05 UTC  CROP  P09 P09_c01.jpg scan_box=251,1367,346,1465 size=679x700
2026-12-01 17:48:05 UTC  CROP  P15 P15_c01.jpg scan_box=405,1730,630,1821 size=700x283
2026-12-01 17:48:06 UTC  CROP  P15 P15_c02.jpg scan_box=1300,1725,1667,1813 size=700x168
2026-12-01 17:48:06 UTC  CROP  P16 P16_c01.jpg scan_box=568,1947,1086,2045 size=700x132
2026-12-01 17:48:06 UTC  CROP  P17 P17_c01.jpg scan_box=469,2094,777,2172 size=700x177
2026-12-01 17:48:51 UTC  READINGS  places=9 letters=18 seen_sha256=dce33506be785e979a3ed21794454ca7b40d337c763ed314e3f65d64e3fdd4e2
2026-12-01 17:49:58 UTC  APPLY  places=9 changed=3 page_sha256=2ba5402925cdea0d9db6903da2aa62bff0dd46b3b5146323d0d812fa5b441175 answers_sha256=0900739049755f311a20edd5fabf2df84dbfe3bb0780aab551230f58c1d880ae unknown_commands=0
2026-12-01 17:49:58 UTC  DONE  all conditions hold
2026-12-01 18:05:05 UTC  DONE  all conditions hold
```
