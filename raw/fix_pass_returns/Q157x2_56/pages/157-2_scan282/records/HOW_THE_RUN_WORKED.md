# How the run worked: Q157x2_56_157-2_282

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_56_157-2_282

Page: cote 157-2, scan 282. Written by tools/done.py from out/progress.log, 2026-12-03 18:36:16 UTC.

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
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:32:07 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=15
2026-12-03 18:32:49 UTC  CROP  P01 P01_c01.jpg scan_box=540,69,712,164 size=700x387
2026-12-03 18:32:49 UTC  CROP  P04 P04_c01.jpg scan_box=1219,808,1404,878 size=700x265
2026-12-03 18:32:49 UTC  CROP  P05 P05_c01.jpg scan_box=694,932,938,1036 size=700x298
2026-12-03 18:32:50 UTC  CROP  P05 P05_c02.jpg scan_box=1251,921,1488,1012 size=700x269
2026-12-03 18:32:50 UTC  CROP  P07 P07_c01.jpg scan_box=1181,1020,1331,1098 size=700x364
2026-12-03 18:32:50 UTC  CROP  P10 P10_c01.jpg scan_box=271,1517,425,1617 size=700x455 on=G04
2026-12-03 18:32:50 UTC  CROP  P15 P15_c01.jpg scan_box=1544,2258,1648,2340 size=700x552
2026-12-03 18:33:45 UTC  CROP  P15 P15_c02.jpg scan_box=1568,2249,1680,2357 size=700x675 on=page.jpg
2026-12-03 18:33:58 UTC  CROP  P07 P07_c02.jpg scan_box=1384,161,1558,226 size=700x261 on=G01
2026-12-03 18:34:30 UTC  READINGS  places=6 letters=6 seen_sha256=b1db6730ffb53d7ae1d353bdc16c853dea132d345e4602dcd1564afcde6c5063
2026-12-03 18:35:56 UTC  APPLY  places=6 changed=4 page_sha256=847918e04fe06170d6a3d0cc72a50d343912d9e7e1139489b32b7e6b519dc031 answers_sha256=fc2295326309aef81db8b76170da61d2234c7af5b9aaafd5c1f40678fcece5d5 unknown_commands=0
2026-12-03 18:35:56 UTC  DONE  all conditions hold
2026-12-03 18:36:16 UTC  DONE  all conditions hold
```
