# How the run worked: N34_16_34_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_16_34_176

Page: cote 34, scan 176. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 3 |

| decided by | places |
|---|---|
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:45:06 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=1
2026-12-01 17:45:25 UTC  CROP  P01 P01_c01.jpg scan_box=622,28,752,85 size=700x307
2026-12-01 17:45:25 UTC  CROP  P07 P07_c01.jpg scan_box=53,292,324,525 size=700x602 on=page.jpg
2026-12-01 17:45:26 UTC  CROP  P19 P19_c01.jpg scan_box=742,909,999,1053 size=700x392
2026-12-01 17:45:36 UTC  READINGS  places=3 letters=6 seen_sha256=aa6976fb48372b9fe045da60673bb61f3f5870a0369a40a966a9ef85be57bf1c
2026-12-01 17:45:43 UTC  CROP  P01 P01_c02.jpg scan_box=491,33,940,133 size=700x156
2026-12-01 17:46:00 UTC  APPLY  places=3 changed=0 page_sha256=067dde9eae38f094a8654e2d23bd21eea1cd3f1147f426a88d17d36bfef33633 answers_sha256=b0a70646103102856563b43d3776c931104a2623cd9b271d9d573efaf37dcc50 unknown_commands=0
2026-12-01 17:46:00 UTC  DONE  all conditions hold
2026-12-01 18:26:20 UTC  DONE  all conditions hold
```
