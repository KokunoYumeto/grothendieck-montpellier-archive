# How the run worked: Q119_10_119_305

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_10_119_305

Page: cote 119, scan 305. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 3 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:08:30 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=3
2026-12-03 08:09:03 UTC  CROP  P01 P01_c01.jpg scan_box=1351,253,1455,299 size=700x310
2026-12-03 08:09:03 UTC  CROP  P01 P01_c02.jpg scan_box=382,292,451,342 size=700x507
2026-12-03 08:09:32 UTC  READINGS  places=3 letters=6 seen_sha256=6d1f5dd7cf4cd659feaa49aa0d719b2d9ab26121d907ee3519fef225be0aafac
2026-12-03 08:10:17 UTC  APPLY  places=3 changed=0 page_sha256=8dab932cc7cd58d0b7bf92d8d5ccd629579fdee63c293fb6fc37c060ee6e6933 answers_sha256=5efcd280378fc9574f0a0bc780c425dd7e7125bf95514e360a317de8c9bb4d1a unknown_commands=0
2026-12-03 08:10:17 UTC  DONE  all conditions hold
2026-12-03 08:24:03 UTC  APPLY  places=3 changed=0 page_sha256=08f24ff13c57d61f0917b0cc1be707f63b9e1d5ad507ec8c2b3343c6aa2e039e answers_sha256=5efcd280378fc9574f0a0bc780c425dd7e7125bf95514e360a317de8c9bb4d1a unknown_commands=0
2026-12-03 08:24:03 UTC  DONE  all conditions hold
2026-12-03 08:25:13 UTC  DONE  all conditions hold
```
