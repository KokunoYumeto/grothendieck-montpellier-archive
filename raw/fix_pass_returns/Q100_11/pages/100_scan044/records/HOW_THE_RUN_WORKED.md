# How the run worked: Q100_11_100_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_11_100_044

Page: cote 100, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 19:11:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| changed, without a close-up | 1 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-03 19:00:19 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=2
2026-12-03 19:01:50 UTC  CROP  P02 P02_c01.jpg scan_box=303,364,464,449 size=700x370
2026-12-03 19:01:50 UTC  CROP  P02 P02_c02.jpg scan_box=1059,977,1348,1083 size=700x257
2026-12-03 19:01:50 UTC  CROP  P02 P02_c03.jpg scan_box=1125,1263,1648,1377 size=700x153
2026-12-03 19:02:28 UTC  CROP  P02 P02_c04.jpg scan_box=229,1550,872,1740 size=700x207
2026-12-03 19:02:28 UTC  CROP  P03 P03_c01.jpg scan_box=71,833,232,928 size=700x413 on=G02
2026-12-03 19:05:45 UTC  READINGS  places=3 letters=3 seen_sha256=31a7dd26e3e0f0b613b988884f2eba73d1c1424d9f0b7863dcae4b71d858bb6a
2026-12-03 19:10:43 UTC  APPLY-STOPPED  rows P02 and P03 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:11:24 UTC  APPLY  places=3 changed=3 page_sha256=ac2b9d6e69c2737ce570a1e6564fe70d9373625b2abfc4048ab8f2b958d68968 answers_sha256=45d7be73b758e17180e5f0e00372e182140f1d41befc5bc7d3bbe6bf977ddebd unknown_commands=0
2026-12-03 19:11:24 UTC  DONE  all conditions hold
```
