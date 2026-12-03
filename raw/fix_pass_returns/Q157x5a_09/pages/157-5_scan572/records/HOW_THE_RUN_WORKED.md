# How the run worked: Q157x5a_09_157-5_572

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_09_157-5_572

Page: cote 157-5, scan 572. Written by tools/done.py from out/progress.log, 2026-12-03 18:21:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:17:22 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=18
2026-12-03 18:18:08 UTC  CROP  P01 P01_c01.jpg scan_box=605,103,669,161 size=700x634
2026-12-03 18:18:08 UTC  CROP  P02 P02_c01.jpg scan_box=924,75,1057,152 size=700x405
2026-12-03 18:18:09 UTC  CROP  P06 P06_c01.jpg scan_box=553,360,635,425 size=700x555
2026-12-03 18:18:09 UTC  CROP  P08 P08_c01.jpg scan_box=795,811,1000,930 size=700x406
2026-12-03 18:18:09 UTC  CROP  P08 P08_c02.jpg scan_box=1335,766,1521,914 size=700x557
2026-12-03 18:18:10 UTC  CROP  P09 P09_c01.jpg scan_box=798,1014,1057,1157 size=700x386
2026-12-03 18:18:10 UTC  CROP  P10 P10_c01.jpg scan_box=601,1132,705,1241 size=668x700
2026-12-03 18:18:11 UTC  CROP  P14 P14_c01.jpg scan_box=554,1472,741,1598 size=700x472
2026-12-03 18:18:11 UTC  CROP  P16 P16_c01.jpg scan_box=1289,1862,1543,1960 size=700x270
2026-12-03 18:18:11 UTC  CROP  P17 P17_c01.jpg scan_box=1042,2099,1378,2174 size=700x156
2026-12-03 18:19:19 UTC  READINGS  places=9 letters=9 seen_sha256=f82db7a679eccd62ff4fd94257eca17d4efbac7505ceaf454ef734768675d8f4
2026-12-03 18:20:14 UTC  CROP  X01 X01_c01.jpg scan_box=1404,331,1546,417 size=700x424 on=G01
2026-12-03 18:21:06 UTC  APPLY  places=9 changed=9 page_sha256=f0776552a9691d21fd070c1dc7f2ed2633c763650995f988c28cd3fd61e4361f answers_sha256=e494c79df6eafab3c9fe5818f3a14f14997dd952e0deea5a80c889d724288071 unknown_commands=0
2026-12-03 18:21:06 UTC  DONE  all conditions hold
```
