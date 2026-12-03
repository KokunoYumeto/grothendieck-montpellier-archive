# How the run worked: Q157x4_01_157-4_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_01_157-4_003

Page: cote 157-4, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P04 (none (G03 x1.00)).

## The log

```
2026-12-03 15:50:56 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=8
2026-12-03 15:51:51 UTC  CROP  P01 P01_c01.jpg scan_box=309,245,387,329 size=650x700
2026-12-03 15:51:52 UTC  CROP  P02 P02_c01.jpg scan_box=942,469,1532,561 size=700x109
2026-12-03 15:51:52 UTC  CROP  P03 P03_c01.jpg scan_box=679,835,877,896 size=700x216
2026-12-03 15:51:52 UTC  CROP  P06 P06_c01.jpg scan_box=542,1659,694,1762 size=700x474
2026-12-03 15:51:52 UTC  CROP  P06 P06_c02.jpg scan_box=554,1793,697,1902 size=700x534
2026-12-03 15:51:53 UTC  CROP  P06 P06_c03.jpg scan_box=785,1696,1074,1798 size=700x247
2026-12-03 15:51:53 UTC  CROP  P05 P05_c01.jpg scan_box=1049,1388,1549,1517 size=700x181
2026-12-03 15:51:53 UTC  CROP  P07 P07_c01.jpg scan_box=1057,2024,1509,2133 size=700x169
2026-12-03 15:52:44 UTC  READINGS  places=5 letters=5 seen_sha256=81104c269cab8ca80d34cb8dd67870d5da7a86fc1af5e499fa5e86900bb77f09
2026-12-03 15:55:27 UTC  APPLY  places=5 changed=4 page_sha256=0039584759dcb1767cadf9a4c186fe258540a1d8130b9a974a15b0efd4944ffc answers_sha256=1d6490c0c8438566f229ec5165486af9ed147cba690889a71521b5d2779e2e60 unknown_commands=0
2026-12-03 15:55:27 UTC  DONE  all conditions hold
```
