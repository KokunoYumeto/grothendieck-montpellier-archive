# How the run worked: Q157x4_70_157-4_349

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_70_157-4_349

Page: cote 157-4, scan 349. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:39 UTC.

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
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:31 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=21
2026-12-03 16:00:27 UTC  CROP  P02 P02_c01.jpg scan_box=1227,126,1339,203 size=700x481
2026-12-03 16:00:27 UTC  CROP  P06 P06_c01.jpg scan_box=819,469,992,557 size=700x356
2026-12-03 16:00:28 UTC  CROP  P07 P07_c01.jpg scan_box=289,818,486,928 size=700x391
2026-12-03 16:00:28 UTC  CROP  P15 P15_c01.jpg scan_box=387,1893,514,1970 size=700x424
2026-12-03 16:00:28 UTC  CROP  P15 P15_c02.jpg scan_box=699,1834,822,1918 size=700x478
2026-12-03 16:00:28 UTC  CROP  P16 P16_c01.jpg scan_box=443,1963,606,2043 size=700x344
2026-12-03 16:00:28 UTC  CROP  P17 P17_c01.jpg scan_box=937,1997,1072,2082 size=700x441
2026-12-03 16:00:29 UTC  CROP  P20 P20_c01.jpg scan_box=836,2187,982,2269 size=700x393
2026-12-03 16:00:29 UTC  CROP  P21 P21_c01.jpg scan_box=1459,2148,1610,2220 size=700x334
2026-12-03 16:01:57 UTC  READINGS  places=8 letters=8 seen_sha256=fd2fe00d8e607aa5ecdfcfb48e991969d8309caf61f5f7ebf6745b7899ad601d
2026-12-03 16:03:53 UTC  CROP  P13 P13_c01.jpg scan_box=294,1476,857,1619 size=700x178 on=G04
2026-12-03 16:04:39 UTC  APPLY  places=8 changed=6 page_sha256=5e38a60dee2de4038239c7f1558c43286f2e12cff8df92738482e3a76a9fb050 answers_sha256=2524aa9d1fb4d937f0f4bb3a6219681f21349126c15361b78b345565180c655b unknown_commands=0
2026-12-03 16:04:39 UTC  DONE  all conditions hold
```
