# How the run worked: Q157x2_86_157-2_429

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_86_157-2_429

Page: cote 157-2, scan 429. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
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
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P03 (none (G03 x0.85)).

## The log

```
2026-12-03 17:00:52 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=20
2026-12-03 17:01:49 UTC  CROP  P02 P02_c01.jpg scan_box=455,899,878,965 size=700x109
2026-12-03 17:01:49 UTC  CROP  P02 P02_c02.jpg scan_box=1063,852,1386,1007 size=700x336
2026-12-03 17:01:49 UTC  CROP  P02 P02_c03.jpg scan_box=451,707,536,861 size=386x700
2026-12-03 17:01:50 UTC  CROP  P04 P04_c01.jpg scan_box=429,1249,570,1358 size=700x541
2026-12-03 17:01:50 UTC  CROP  P05 P05_c01.jpg scan_box=465,1348,681,1445 size=700x314
2026-12-03 17:01:50 UTC  CROP  P08 P08_c01.jpg scan_box=823,1558,924,1617 size=700x409
2026-12-03 17:01:50 UTC  CROP  P15 P15_c01.jpg scan_box=567,1860,689,1926 size=700x379
2026-12-03 17:01:50 UTC  CROP  P18 P18_c01.jpg scan_box=466,1953,888,2051 size=700x163
2026-12-03 17:01:51 UTC  CROP  P20 P20_c01.jpg scan_box=885,2128,1175,2212 size=700x203
2026-12-03 17:02:53 UTC  READINGS  places=8 letters=8 seen_sha256=753b88de975c0cf1847b5b7fb5427bb847b23b95b956052e95f03952e924d3f0
2026-12-03 17:04:04 UTC  CROP  X01 X01_c01.jpg scan_box=1132,1012,1473,1073 size=700x125 on=G02
2026-12-03 17:05:59 UTC  APPLY  places=8 changed=7 page_sha256=70fe5c6193bb381f2837239fc17500561446ec9339614263a7496be9a6404853 answers_sha256=21831bfdb9e58e08a49ff994cb190a1316d6cb292511d39e4ccd31637f0c2669 unknown_commands=0
2026-12-03 17:05:59 UTC  DONE  all conditions hold
2026-12-03 17:19:56 UTC  DONE  all conditions hold
```
