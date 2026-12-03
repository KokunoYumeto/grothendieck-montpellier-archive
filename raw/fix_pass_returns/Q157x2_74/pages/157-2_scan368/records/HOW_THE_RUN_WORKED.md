# How the run worked: Q157x2_74_157-2_368

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_74_157-2_368

Page: cote 157-2, scan 368. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:02 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=24
2026-12-03 15:43:58 UTC  CROP  P03 P03_c01.jpg scan_box=958,82,1028,164 size=598x700
2026-12-03 15:43:59 UTC  CROP  P04 P04_c01.jpg scan_box=1207,99,1500,183 size=700x201
2026-12-03 15:43:59 UTC  CROP  P05 P05_c01.jpg scan_box=631,185,881,284 size=700x277
2026-12-03 15:44:00 UTC  CROP  P06 P06_c01.jpg scan_box=727,367,945,437 size=700x225
2026-12-03 15:44:00 UTC  CROP  P13 P13_c01.jpg scan_box=1264,1161,1573,1260 size=700x224
2026-12-03 15:44:00 UTC  CROP  P18 P18_c01.jpg scan_box=1042,1629,1461,1766 size=700x229
2026-12-03 15:44:01 UTC  CROP  P19 P19_c01.jpg scan_box=965,1749,1169,1873 size=700x425
2026-12-03 15:44:01 UTC  CROP  P21 P21_c01.jpg scan_box=629,1980,1089,2081 size=700x154
2026-12-03 15:44:01 UTC  CROP  P21 P21_c02.jpg scan_box=1084,1952,1412,2056 size=700x222
2026-12-03 15:44:01 UTC  CROP  P23 P23_c01.jpg scan_box=960,2114,1188,2219 size=700x322
2026-12-03 15:44:02 UTC  CROP  P24 P24_c01.jpg scan_box=275,2233,758,2334 size=700x146
2026-12-03 15:45:37 UTC  READINGS  places=10 letters=10 seen_sha256=6c6d17caeb84f0df730554804fc6a4c1231c967a304146fdd8a84b8dd988d13e
2026-12-03 15:49:02 UTC  APPLY  places=10 changed=7 page_sha256=54e158e455430560f1dceafd29fb99a0d69cf6c7dcb2b035419a474e93fe4a17 answers_sha256=1f5e4867096417023cdd223af3b3f25eb5aeb671466ac288a588a11c931ff2ae unknown_commands=0
2026-12-03 15:49:02 UTC  DONE  all conditions hold
```
