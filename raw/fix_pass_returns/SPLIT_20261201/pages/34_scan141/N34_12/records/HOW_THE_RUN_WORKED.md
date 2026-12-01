# How the run worked: N34_12_34_141

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_12_34_141

Page: cote 34, scan 141. Written by tools/done.py from out/progress.log, 2026-12-01 18:10:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:41:24 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-01 17:41:58 UTC  CROP  P01 P01_c01.jpg scan_box=661,126,755,206 size=700x596
2026-12-01 17:42:00 UTC  CROP  P01 P01_c02.jpg scan_box=1101,138,1195,192 size=700x402
2026-12-01 17:42:28 UTC  READINGS  places=1 letters=2 seen_sha256=d252b52e8528e7d045c6529bb3107f741a731e4554183978ae75b162d5dd90ab
2026-12-01 17:43:41 UTC  APPLY  places=1 changed=0 page_sha256=a6e2ecd721ac7a9dfcb876761783207130255bc69c50a4a1b91f96a9c917fb50 answers_sha256=9aa26dfde74308bfa4863e4ef68f4f50c61e15a7889d8b1d69ba5a5392218c0e unknown_commands=0
2026-12-01 17:43:41 UTC  DONE  all conditions hold
2026-12-01 18:10:08 UTC  DONE  all conditions hold
```
