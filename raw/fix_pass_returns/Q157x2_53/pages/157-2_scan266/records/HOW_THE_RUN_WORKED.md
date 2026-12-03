# How the run worked: Q157x2_53_157-2_266

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_53_157-2_266

Page: cote 157-2, scan 266. Written by tools/done.py from out/progress.log, 2026-12-03 16:20:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:04:30 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=32
2026-12-03 16:05:48 UTC  CROP  P02 P02_c01.jpg scan_box=930,172,1012,232 size=700x512
2026-12-03 16:05:49 UTC  CROP  P04 P04_c01.jpg scan_box=1400,171,1672,275 size=700x268 on=page.jpg
2026-12-03 16:05:49 UTC  CROP  P04 P04_c02.jpg scan_box=316,226,877,286 size=700x75
2026-12-03 16:05:50 UTC  CROP  P07 P07_c01.jpg scan_box=525,347,702,411 size=700x253
2026-12-03 16:05:51 UTC  CROP  P08 P08_c01.jpg scan_box=754,344,861,398 size=700x353
2026-12-03 16:05:51 UTC  CROP  P11 P11_c01.jpg scan_box=255,520,444,616 size=700x356
2026-12-03 16:05:52 UTC  CROP  P18 P18_c01.jpg scan_box=1007,809,1182,884 size=700x300
2026-12-03 16:05:52 UTC  CROP  P19 P19_c01.jpg scan_box=956,872,1161,964 size=700x314
2026-12-03 16:05:53 UTC  CROP  P20 P20_c01.jpg scan_box=880,1050,1144,1122 size=700x191
2026-12-03 16:05:53 UTC  CROP  P21 P21_c01.jpg scan_box=1412,1167,1536,1243 size=700x429
2026-12-03 16:05:54 UTC  CROP  P24 P24_c01.jpg scan_box=994,1414,1334,1512 size=700x202
2026-12-03 16:07:32 UTC  READINGS  places=10 letters=10 seen_sha256=c60df73810f0b53ac1d69ee4b5fd0448edfee901c091999fd864c7b9caa46342
2026-12-03 16:09:28 UTC  CROP  P10 P10_c01.jpg scan_box=719,411,936,480 size=700x223 on=G01
2026-12-03 16:10:23 UTC  APPLY  places=10 changed=7 page_sha256=dca3e8db80f3658cdffb3cee50e9b9a3b9f19a7fc71315353f0c1c77bb5d94c5 answers_sha256=300c0ca5d355d5073ac120b1006b0ca5e6d603f2b8767b93489681b755945fb1 unknown_commands=0
2026-12-03 16:10:23 UTC  DONE  all conditions hold
2026-12-03 16:20:53 UTC  DONE  all conditions hold
```
