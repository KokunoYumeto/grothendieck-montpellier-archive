# How the run worked: Q157x3_17_157-3_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_17_157-3_084

Page: cote 157-3, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 18:21:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:18:55 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=16
2026-12-03 18:19:23 UTC  CROP  P02 P02_c01.jpg scan_box=352,510,633,613 size=700x257
2026-12-03 18:19:24 UTC  CROP  P03 P03_c01.jpg scan_box=192,572,721,744 size=700x228
2026-12-03 18:19:24 UTC  CROP  P03 P03_c02.jpg scan_box=1059,536,1389,643 size=700x227
2026-12-03 18:19:25 UTC  CROP  P04 P04_c01.jpg scan_box=672,780,916,874 size=700x270
2026-12-03 18:19:25 UTC  CROP  P06 P06_c01.jpg scan_box=901,933,1018,1008 size=700x449
2026-12-03 18:19:25 UTC  CROP  P08 P08_c01.jpg scan_box=424,1165,715,1297 size=700x318
2026-12-03 18:19:26 UTC  CROP  P10 P10_c01.jpg scan_box=1084,1523,1357,1605 size=700x210
2026-12-03 18:19:26 UTC  CROP  P16 P16_c01.jpg scan_box=1080,2187,1376,2263 size=700x180
2026-12-03 18:20:25 UTC  READINGS  places=7 letters=7 seen_sha256=aa3280c3b50c12fde2967a56f324498db920c0bb895c2ea5c6a5a51a5ef09a34
2026-12-03 18:21:49 UTC  APPLY  places=7 changed=6 page_sha256=097883ee9d27884d0e79d7924ce4994578eef48be78fd209bdbcfc9fe34c1d7d answers_sha256=9d76bd2bcefaf54eb54d0f400c0d660396b9bb605f006a6d57944ccf20312690 unknown_commands=0
2026-12-03 18:21:49 UTC  DONE  all conditions hold
```
