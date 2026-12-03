# How the run worked: Q157x5_53_157-5_267

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_53_157-5_267

Page: cote 157-5, scan 267. Written by tools/done.py from out/progress.log, 2026-12-03 17:13:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:09:17 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=16
2026-12-03 17:09:57 UTC  CROP  P03 P03_c01.jpg scan_box=878,174,999,303 size=657x700
2026-12-03 17:09:57 UTC  CROP  P10 P10_c01.jpg scan_box=1372,1318,1521,1429 size=700x521
2026-12-03 17:09:57 UTC  CROP  P11 P11_c01.jpg scan_box=1226,1502,1591,1591 size=700x171
2026-12-03 17:09:58 UTC  CROP  P14 P14_c01.jpg scan_box=1153,1938,1419,2027 size=700x234
2026-12-03 17:09:58 UTC  CROP  P15 P15_c01.jpg scan_box=516,2259,715,2335 size=700x267
2026-12-03 17:09:58 UTC  CROP  P16 P16_c01.jpg scan_box=751,2254,829,2332 size=700x700
2026-12-03 17:10:51 UTC  READINGS  places=6 letters=6 seen_sha256=d43f4d926f9a9ae91aeae288f6fff8df98c03596d14b100f8920501e84ff49a0
2026-12-03 17:12:29 UTC  CROP  X01 X01_c01.jpg scan_box=355,738,440,795 size=700x469 on=G02
2026-12-03 17:12:29 UTC  CROP  X02 X02_c01.jpg scan_box=395,1619,495,1677 size=700x406 on=G04
2026-12-03 17:13:15 UTC  APPLY  places=6 changed=6 page_sha256=36e8aa6061d24af26a8a188eb6a2632b042ad89fa387945002d7c718e2aee345 answers_sha256=3b286e04383a478f395b7a63c4807bf2fe7fe5c6f61c269e1cd6e20b8040c19e unknown_commands=0
2026-12-03 17:13:15 UTC  DONE  all conditions hold
```
