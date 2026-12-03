# How the run worked: Q156x1_01_156-1_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_01_156-1_002

Page: cote 156-1, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 19:30:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:02:26 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=5
2026-12-03 19:02:56 UTC  CROP  P01 P01_c01.jpg scan_box=364,256,444,316 size=700x525
2026-12-03 19:02:56 UTC  CROP  P02 P02_c01.jpg scan_box=472,614,694,694 size=700x252
2026-12-03 19:02:56 UTC  CROP  P03 P03_c01.jpg scan_box=316,966,550,1097 size=700x392
2026-12-03 19:02:56 UTC  CROP  P04 P04_c01.jpg scan_box=1228,873,1383,963 size=700x406
2026-12-03 19:02:56 UTC  CROP  P05 P05_c01.jpg scan_box=969,1173,1087,1256 size=700x492
2026-12-03 19:02:56 UTC  CROP  P06 P06_c01.jpg scan_box=15,79,227,295 size=687x700
2026-12-03 19:02:56 UTC  CROP  P08 P08_c01.jpg scan_box=11,570,615,1353 size=540x700
2026-12-03 19:02:57 UTC  CROP  P05 P05_c02.jpg scan_box=716,2044,1657,2244 size=700x149
2026-12-03 19:03:49 UTC  CROP  P08 P08_c02.jpg scan_box=319,658,543,938 size=560x700
2026-12-03 19:04:28 UTC  READINGS  places=7 letters=13 seen_sha256=6ff2a855b2dc58f9888f50c648a01da5bfbca0f46adf3c733a0c59fc4b7c4975
2026-12-03 19:05:13 UTC  CROP  X01 X01_c01.jpg scan_box=1518,858,1658,947 size=700x445 on=G03
2026-12-03 19:06:58 UTC  APPLY  places=7 changed=7 page_sha256=8258d2e2e50e1598fa3c59972b555da27eac3e5f09044585abb00ae500622532 answers_sha256=6c420c9223efc9a408fe35f009df4a646421ac4df2d72039e1184333f4786f70 unknown_commands=0
2026-12-03 19:06:58 UTC  DONE  all conditions hold
2026-12-03 19:26:36 UTC  APPLY  places=7 changed=7 page_sha256=8974eaa63c1c279e11839edd3415b41daba30f696c3710662947cc9c516fd906 answers_sha256=14da54dcf82bd8e9b97ca92deb33535b9200c21d4cd727ec545a0243e26ef02c unknown_commands=0
2026-12-03 19:26:36 UTC  DONE  all conditions hold
2026-12-03 19:30:11 UTC  DONE  all conditions hold
```
