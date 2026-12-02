# How the run worked: Q161x5_01_161-5_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x5_01_161-5_020

Page: cote 161-5, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 10 |

| decided by | places |
|---|---|
| PAGE | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:34:19 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=39
2026-12-02 19:35:26 UTC  CROP  P24 P24_c01.jpg scan_box=963,831,1042,878 size=700x416 on=G03
2026-12-02 19:35:26 UTC  CROP  P08 P08_c01.jpg scan_box=654,538,703,581 size=700x614
2026-12-02 19:35:27 UTC  CROP  P29 P29_c01.jpg scan_box=951,1055,997,1097 size=700x639
2026-12-02 19:35:27 UTC  CROP  P10 P10_c01.jpg scan_box=241,576,311,617 size=700x410
2026-12-02 19:35:28 UTC  CROP  P12 P12_c01.jpg scan_box=758,576,807,618 size=700x600
2026-12-02 19:35:29 UTC  CROP  P14 P14_c01.jpg scan_box=448,611,519,653 size=700x414
2026-12-02 19:35:30 UTC  CROP  P17 P17_c01.jpg scan_box=956,672,1007,714 size=700x576
2026-12-02 19:35:30 UTC  CROP  P22 P22_c01.jpg scan_box=836,792,884,837 size=700x656
2026-12-02 19:35:31 UTC  CROP  P30 P30_c01.jpg scan_box=667,1092,749,1133 size=700x350
2026-12-02 19:35:32 UTC  CROP  P31 P31_c01.jpg scan_box=698,1128,743,1168 size=700x622
2026-12-02 19:35:32 UTC  CROP  P32 P32_c01.jpg scan_box=1085,1244,1133,1286 size=700x612
2026-12-02 19:35:33 UTC  CROP  P41 P41_c01.jpg scan_box=17,774,260,943 size=700x487 on=G03
2026-12-02 19:35:34 UTC  CROP  P41 P41_c02.jpg scan_box=87,878,209,940 size=700x356 on=G03
2026-12-02 19:36:27 UTC  READINGS  places=11 letters=12 seen_sha256=43721fa13292d7a3cf137a9cae4069d67590c67033d191be5a684a0434e42b2e
2026-12-02 19:37:10 UTC  APPLY  places=11 changed=10 page_sha256=2b331d62bea7766af189834f8b99dcc29371e8643daa1512d481b119dc8fdbcb answers_sha256=69403cb1e177cbae59e87bdb6b5c50eff9b6ad07a3c55e814049a02e1d2a43cc unknown_commands=0
2026-12-02 19:37:10 UTC  DONE  all conditions hold
2026-12-02 19:42:56 UTC  DONE  all conditions hold
```
