# How the run worked: N34_01_34_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_01_34_018

Page: cote 34, scan 18. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:40:15 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=10
2026-12-01 17:41:00 UTC  CROP  P05 P05_c01.jpg scan_box=273,388,410,457 size=700x353
2026-12-01 17:41:01 UTC  CROP  P06 P06_c01.jpg scan_box=644,422,810,532 size=700x464
2026-12-01 17:41:03 UTC  CROP  P06 P06_c02.jpg scan_box=860,425,992,523 size=700x520
2026-12-01 17:41:05 UTC  CROP  P06 P06_c03.jpg scan_box=1004,407,1258,513 size=700x292
2026-12-01 17:41:06 UTC  CROP  P08 P08_c01.jpg scan_box=851,643,1075,743 size=700x312
2026-12-01 17:41:07 UTC  CROP  P12 P12_c01.jpg scan_box=546,1045,792,1115 size=700x199
2026-12-01 17:41:09 UTC  CROP  P22 P22_c01.jpg scan_box=251,1963,515,2051 size=700x233
2026-12-01 17:41:11 UTC  CROP  P24 P24_c01.jpg scan_box=517,2034,646,2081 size=700x255
2026-12-01 17:41:13 UTC  CROP  P25 P25_c01.jpg scan_box=795,2033,897,2110 size=700x528
2026-12-01 17:41:44 UTC  CROP  P06 P06_c04.jpg scan_box=1080,450,1180,514 size=700x448
2026-12-01 17:42:09 UTC  READINGS  places=7 letters=13 seen_sha256=409b61faac9cfa843f0c7de19b927f0e38df06c7f790efacf8e509132ba847e2
2026-12-01 17:43:36 UTC  APPLY  places=7 changed=1 page_sha256=b68099431fb07c5d61c8f459ef21b66ddea81b8fd1603bfeb631bcd9cb4e67a8 answers_sha256=69a5d59d15acbb454c414c7ec7aafad730db0c495df81c47bc09415db4ca0924 unknown_commands=0
2026-12-01 17:43:36 UTC  DONE  all conditions hold
2026-12-01 18:08:02 UTC  DONE  all conditions hold
```
