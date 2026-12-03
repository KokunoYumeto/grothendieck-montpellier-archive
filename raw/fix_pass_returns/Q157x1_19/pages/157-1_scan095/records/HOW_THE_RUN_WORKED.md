# How the run worked: Q157x1_19_157-1_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_19_157-1_095

Page: cote 157-1, scan 95. Written by tools/done.py from out/progress.log, 2026-12-03 18:35:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:24:25 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=15
2026-12-03 18:25:14 UTC  CROP  P01 P01_c01.jpg scan_box=388,292,610,381 size=700x281
2026-12-03 18:25:14 UTC  CROP  P02 P02_c01.jpg scan_box=472,391,594,493 size=700x585
2026-12-03 18:25:14 UTC  CROP  P02 P02_c02.jpg scan_box=927,370,1293,479 size=700x208
2026-12-03 18:25:14 UTC  CROP  P03 P03_c01.jpg scan_box=509,579,881,687 size=700x203
2026-12-03 18:25:14 UTC  CROP  P03 P03_c02.jpg scan_box=1040,538,1319,663 size=700x314
2026-12-03 18:25:15 UTC  CROP  P04 P04_c01.jpg scan_box=660,703,1060,789 size=700x150
2026-12-03 18:25:15 UTC  CROP  P06 P06_c01.jpg scan_box=985,803,1346,959 size=700x302
2026-12-03 18:25:15 UTC  CROP  P10 P10_c01.jpg scan_box=206,1978,488,2154 size=700x437 on=G03
2026-12-03 18:25:15 UTC  CROP  P11 P11_c01.jpg scan_box=798,2076,1071,2194 size=700x303 on=G03
2026-12-03 18:25:15 UTC  CROP  P14 P14_c01.jpg scan_box=974,2233,1277,2337 size=700x240
2026-12-03 18:26:42 UTC  CROP  P02 P02_c03.jpg scan_box=1142,380,1210,454 size=643x700
2026-12-03 18:26:42 UTC  CROP  P03 P03_c03.jpg scan_box=708,583,779,669 size=578x700
2026-12-03 18:27:11 UTC  READINGS  places=8 letters=8 seen_sha256=5d58868007a8e2ef43190976e8b37a9c66ba07fd8dfbf4f3db822fd1aa2cd42e
2026-12-03 18:29:55 UTC  APPLY  places=8 changed=8 page_sha256=9f87ce7f74141a7214eeea8b97f47162aead95b2e598fae7701e860f39ad0e41 answers_sha256=315c81ad6a92d0775ce2fa794af2ef34ab15149c4d905e30270376533c0171ea unknown_commands=0
2026-12-03 18:29:55 UTC  DONE  all conditions hold
2026-12-03 18:35:36 UTC  DONE  all conditions hold
```
