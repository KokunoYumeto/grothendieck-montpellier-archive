# How the run worked: N34_05_34_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_05_34_064

Page: cote 34, scan 64. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:46:43 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=5
2026-12-01 17:47:00 UTC  CROP  P03 P03_c01.jpg scan_box=1091,462,1238,533 size=700x338
2026-12-01 17:47:00 UTC  CROP  P04 P04_c01.jpg scan_box=1186,523,1344,571 size=700x213
2026-12-01 17:47:01 UTC  CROP  P05 P05_c01.jpg scan_box=573,611,646,668 size=700x547
2026-12-01 17:47:02 UTC  CROP  P07 P07_c01.jpg scan_box=998,668,1147,746 size=700x366
2026-12-01 17:47:03 UTC  CROP  P10 P10_c01.jpg scan_box=1459,734,1597,817 size=700x421
2026-12-01 17:47:42 UTC  READINGS  places=5 letters=10 seen_sha256=9405d80ce19fbc42df40bbef21a8abedebad6a8382f902be47d2e7621a508247
2026-12-01 17:48:12 UTC  CROP  P03 P03_c02.jpg scan_box=1051,422,1250,534 size=700x394
2026-12-01 17:48:12 UTC  CROP  P07 P07_c02.jpg scan_box=1406,575,1533,649 size=700x408
2026-12-01 17:49:27 UTC  APPLY  places=5 changed=4 page_sha256=e3e629d6c623fafe05c770e53db5d56f046dec6c61bc7352d2269d23ebbfd647 answers_sha256=801d9791de212230301257bcb7d98c9151e43d4b30f13b91d668e9b02a444374 unknown_commands=0
2026-12-01 17:49:27 UTC  DONE  all conditions hold
2026-12-01 18:11:06 UTC  DONE  all conditions hold
```
