# How the run worked: Q83_12_83_218

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_12_83_218

Page: cote 83, scan 218. Written by tools/done.py from out/progress.log, 2026-12-03 18:56:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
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
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: X02 (none (G02 x1.00)).

## The log

```
2026-12-03 18:51:18 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=20
2026-12-03 18:52:05 UTC  CROP  P02 P02_c01.jpg scan_box=515,745,645,796 size=700x275
2026-12-03 18:52:05 UTC  CROP  P08 P08_c01.jpg scan_box=1558,1285,1630,1344 size=700x574
2026-12-03 18:52:05 UTC  CROP  P19 P19_c01.jpg scan_box=281,2167,560,2230 size=700x158
2026-12-03 18:52:05 UTC  CROP  P03 P03_c01.jpg scan_box=1292,720,1595,798 size=700x180
2026-12-03 18:52:06 UTC  CROP  P15 P15_c01.jpg scan_box=440,1930,642,1990 size=700x208
2026-12-03 18:52:58 UTC  READINGS  places=4 letters=4 seen_sha256=0f95aef38fd08d471b9646065a3f67ad47809338a5b71eb0fcb998a1d103c7d0
2026-12-03 18:53:42 UTC  CROP  P21 P21_c01.jpg scan_box=1504,1663,1616,1751 size=700x550 on=page.jpg
2026-12-03 18:55:48 UTC  APPLY  places=4 changed=5 page_sha256=28c251ca8721cb821b411e53cae4d915f7a37dd2b6678ad9b80b9d28692d754d answers_sha256=c2c81d0284b50247d94dc9bd5642337289e41ff0edd2dbda97f89738b8683a94 unknown_commands=0
2026-12-03 18:55:48 UTC  DONE  all conditions hold
2026-12-03 18:56:10 UTC  DONE  all conditions hold
```
