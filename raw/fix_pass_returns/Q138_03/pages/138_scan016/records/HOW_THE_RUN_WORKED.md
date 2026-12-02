# How the run worked: Q138_03_138_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_03_138_016

Page: cote 138, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 13:35:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:36 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=15
2026-12-02 13:02:12 UTC  CROP  P02 P02_c01.jpg scan_box=907,225,1207,374 size=700x348
2026-12-02 13:02:12 UTC  CROP  P03 P03_c01.jpg scan_box=777,922,1359,1057 size=700x162
2026-12-02 13:02:12 UTC  CROP  P04 P04_c01.jpg scan_box=839,1409,1026,1524 size=700x430
2026-12-02 13:02:12 UTC  CROP  P04 P04_c02.jpg scan_box=1171,1407,1462,1519 size=700x269
2026-12-02 13:02:12 UTC  CROP  P05 P05_c01.jpg scan_box=867,1504,1165,1639 size=700x317
2026-12-02 13:02:13 UTC  CROP  P06 P06_c01.jpg scan_box=780,1800,937,1881 size=700x361
2026-12-02 13:02:13 UTC  CROP  P13 P13_c01.jpg scan_box=445,2203,817,2311 size=700x203
2026-12-02 13:02:13 UTC  CROP  P13 P13_c02.jpg scan_box=1176,2211,1315,2310 size=700x499
2026-12-02 13:03:23 UTC  CROP  X01 X01_c01.jpg scan_box=904,1800,1187,1881 size=700x200 on=G03
2026-12-02 13:03:24 UTC  READINGS  places=6 letters=12 seen_sha256=5feea8a441b9962041bf6f59ae195c3624a9fbc4acd7281630804124ab888100
2026-12-02 13:06:43 UTC  APPLY  places=6 changed=5 page_sha256=6d6d95b136412f7f7234551a0e58f24ef42516c5f87541640f563640921aade3 answers_sha256=66c09c3fc13c91a74053174754e6e46918ece2fae5ee00055ca38d858b86f6bb unknown_commands=0
2026-12-02 13:06:43 UTC  DONE  all conditions hold
2026-12-02 13:29:36 UTC  APPLY  places=6 changed=5 page_sha256=6d6d95b136412f7f7234551a0e58f24ef42516c5f87541640f563640921aade3 answers_sha256=a3aa1342da5794009d455c36e72cdf917124398352a6bbfac461bcbf879532dc unknown_commands=0
2026-12-02 13:29:36 UTC  DONE  all conditions hold
2026-12-02 13:32:36 UTC  DONE  all conditions hold
2026-12-02 13:35:49 UTC  DONE  all conditions hold
```
