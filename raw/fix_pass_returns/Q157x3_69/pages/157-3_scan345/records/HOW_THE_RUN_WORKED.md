# How the run worked: Q157x3_69_157-3_345

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_69_157-3_345

Page: cote 157-3, scan 345. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:50 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=14
2026-12-03 15:51:05 UTC  CROP  P01 P01_c01.jpg scan_box=684,27,773,91 size=700x503
2026-12-03 15:51:06 UTC  CROP  P02 P02_c01.jpg scan_box=735,226,920,341 size=700x435
2026-12-03 15:51:06 UTC  CROP  P02 P02_c02.jpg scan_box=777,330,928,423 size=700x431
2026-12-03 15:51:06 UTC  CROP  P06 P06_c01.jpg scan_box=809,959,922,1045 size=700x533
2026-12-03 15:51:06 UTC  CROP  P13 P13_c01.jpg scan_box=1154,1746,1555,1843 size=700x169
2026-12-03 15:51:07 UTC  CROP  P14 P14_c01.jpg scan_box=719,2175,947,2341 size=700x510
2026-12-03 15:51:07 UTC  CROP  P14 P14_c02.jpg scan_box=938,2146,1113,2341 size=628x700
2026-12-03 15:51:07 UTC  CROP  P15 P15_c01.jpg scan_box=12,1558,288,1875 size=609x700 on=G05
2026-12-03 15:51:07 UTC  CROP  P15 P15_c02.jpg scan_box=186,1359,550,1657 size=700x573 on=G05
2026-12-03 15:51:07 UTC  CROP  P15 P15_c03.jpg scan_box=19,1768,258,2095 size=512x700 on=G05
2026-12-03 15:52:36 UTC  READINGS  places=6 letters=6 seen_sha256=8a16e72fe33f50fa18c431e853d5f37f256da19192d693f77feefafaa02dc4c9
2026-12-03 15:53:46 UTC  CROP  X01 X01_c01.jpg scan_box=1325,555,1429,635 size=700x538 on=G03
2026-12-03 15:53:46 UTC  CROP  X02 X02_c01.jpg scan_box=1355,1739,1553,1834 size=700x336 on=G05
2026-12-03 15:53:46 UTC  CROP  P11 P11_c01.jpg scan_box=1299,1301,1659,1396 size=700x185
2026-12-03 15:55:18 UTC  APPLY  places=6 changed=8 page_sha256=8461bd3bce5cc6527992cdf7c7722cc9aed43ff3c170f7938a27c5c4505fac1a answers_sha256=1b16dab8f1d7fbdf75feee5aae40c1d2b7423d8f96a844766db112873afe999c unknown_commands=0
2026-12-03 15:55:19 UTC  DONE  all conditions hold
```
