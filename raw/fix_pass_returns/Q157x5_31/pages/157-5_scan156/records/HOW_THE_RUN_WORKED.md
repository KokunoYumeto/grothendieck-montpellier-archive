# How the run worked: Q157x5_31_157-5_156

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_31_157-5_156

Page: cote 157-5, scan 156. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:13:16 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=17
2026-12-03 20:13:26 UTC  CROP  P02 P02_c01.jpg scan_box=567,325,771,437 size=700x384
2026-12-03 20:13:26 UTC  CROP  P03 P03_c01.jpg scan_box=709,331,928,429 size=700x313
2026-12-03 20:13:26 UTC  CROP  P07 P07_c01.jpg scan_box=341,540,599,650 size=700x298
2026-12-03 20:13:26 UTC  CROP  P07 P07_c02.jpg scan_box=1306,540,1676,665 size=700x236
2026-12-03 20:13:26 UTC  CROP  P08 P08_c01.jpg scan_box=913,639,1661,751 size=700x105
2026-12-03 20:13:26 UTC  CROP  P12 P12_c01.jpg scan_box=293,1723,845,1853 size=700x165 on=G03
2026-12-03 20:13:26 UTC  CROP  P14 P14_c01.jpg scan_box=837,1759,1093,1928 size=700x462 on=G03
2026-12-03 20:13:26 UTC  CROP  P17 P17_c01.jpg scan_box=835,2218,1188,2315 size=700x192
2026-12-03 20:13:27 UTC  CROP  P01 P01_c01.jpg scan_box=690,204,929,351 size=700x431
2026-12-03 20:13:39 UTC  READINGS  places=7 letters=7 seen_sha256=cbaea0c140b2ab17cebeec7aae832e4ffa8c5fe4749f825933f3a3ab1540b969
2026-12-03 20:14:07 UTC  APPLY  places=7 changed=7 page_sha256=beab15cf9702b75d06218108d0c6f98778f4c63be1c2efc4414ddb0d12d2785f answers_sha256=40514fc5683ec82818bfcdfa4197157e8ec37ecebfa9f133906b085d13329092 unknown_commands=0
2026-12-03 20:14:07 UTC  DONE  all conditions hold
2026-12-03 20:18:30 UTC  DONE  all conditions hold
```
