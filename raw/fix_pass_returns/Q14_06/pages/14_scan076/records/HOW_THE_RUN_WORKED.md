# How the run worked: Q14_06_14_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_06_14_076

Page: cote 14, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 08:51:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:29:56 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=10
2026-12-03 08:31:52 UTC  CROP  P01 P01_c01.jpg scan_box=136,74,407,173 size=700x256
2026-12-03 08:31:53 UTC  CROP  P03 P03_c01.jpg scan_box=895,92,1215,173 size=700x177
2026-12-03 08:31:53 UTC  CROP  P04 P04_c01.jpg scan_box=931,261,1113,364 size=700x396
2026-12-03 08:31:53 UTC  CROP  P04 P04_c02.jpg scan_box=1425,238,1656,350 size=700x339
2026-12-03 08:31:53 UTC  CROP  P05 P05_c01.jpg scan_box=275,411,565,548 size=700x331
2026-12-03 08:31:53 UTC  CROP  P05 P05_c02.jpg scan_box=620,606,839,698 size=700x294
2026-12-03 08:31:53 UTC  CROP  P06 P06_c01.jpg scan_box=1145,441,1401,529 size=700x241
2026-12-03 08:31:53 UTC  CROP  P07 P07_c01.jpg scan_box=506,829,611,977 size=497x700
2026-12-03 08:31:53 UTC  CROP  P08 P08_c01.jpg scan_box=569,1584,897,1679 size=700x203
2026-12-03 08:31:54 UTC  CROP  P09 P09_c01.jpg scan_box=649,1962,796,2060 size=700x467
2026-12-03 08:31:54 UTC  CROP  P09 P09_c02.jpg scan_box=1133,1809,1307,1914 size=700x422
2026-12-03 08:31:54 UTC  CROP  P10 P10_c01.jpg scan_box=1262,1932,1661,2023 size=700x160
2026-12-03 08:31:54 UTC  CROP  P10 P10_c02.jpg scan_box=1382,2014,1548,2136 size=700x514
2026-12-03 08:31:54 UTC  CROP  P11 P11_c01.jpg scan_box=17,1916,514,2102 size=700x262 on=G03
2026-12-03 08:34:57 UTC  READINGS  places=11 letters=22 seen_sha256=510668a86bb5a717d1fc7dfc35ffc1801a34b83e67f344181155d58257e76cb4
2026-12-03 08:37:52 UTC  CROP  P06 P06_c02.jpg scan_box=637,609,711,683 size=700x700
2026-12-03 08:39:35 UTC  APPLY  places=11 changed=8 page_sha256=e1b5d4286f8806fba3351b1cd775981edba940076d8a44b63be15d37dd6da0db answers_sha256=92abb0b0463ab2739d7f0674dbdbeccd15fa3c60a46d99d170379454fcca845a unknown_commands=2
2026-12-03 08:39:36 UTC  DONE  all conditions hold
2026-12-03 08:41:51 UTC  DONE  all conditions hold
2026-12-03 08:51:28 UTC  DONE  all conditions hold
```
