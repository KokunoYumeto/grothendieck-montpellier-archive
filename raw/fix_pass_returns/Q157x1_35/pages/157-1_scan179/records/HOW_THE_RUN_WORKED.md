# How the run worked: Q157x1_35_157-1_179

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_35_157-1_179

Page: cote 157-1, scan 179. Written by tools/done.py from out/progress.log, 2026-12-03 18:31:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:26:01 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=21
2026-12-03 18:26:38 UTC  CROP  P02 P02_c01.jpg scan_box=542,203,836,303 size=700x238
2026-12-03 18:26:38 UTC  CROP  P12 P12_c01.jpg scan_box=423,1617,853,1739 size=700x199
2026-12-03 18:26:38 UTC  CROP  P14 P14_c01.jpg scan_box=894,1776,1458,1886 size=700x137
2026-12-03 18:26:38 UTC  CROP  P15 P15_c01.jpg scan_box=873,1879,1024,1980 size=700x468
2026-12-03 18:26:38 UTC  CROP  P17 P17_c01.jpg scan_box=1437,1980,1535,2032 size=700x371 on=G05
2026-12-03 18:26:39 UTC  CROP  P21 P21_c01.jpg scan_box=756,2250,815,2319 size=599x700
2026-12-03 18:27:32 UTC  READINGS  places=6 letters=6 seen_sha256=d2d639ae600ebd82c165e4926bc67cddece9811689263663be131eafd9cb6a71
2026-12-03 18:28:18 UTC  CROP  X01 X01_c01.jpg scan_box=1062,2084,1151,2137 size=700x417 on=G05
2026-12-03 18:28:40 UTC  APPLY  places=6 changed=4 page_sha256=c64beb54b932dcd49ac65f2bf8005d49ac9a1202ddb3784201c9537fd5218d43 answers_sha256=d29d2729808abf5de6bb08c44059db7cbfbb60253196534ac204196cb348824e unknown_commands=0
2026-12-03 18:28:40 UTC  DONE  all conditions hold
2026-12-03 18:31:34 UTC  DONE  all conditions hold
```
