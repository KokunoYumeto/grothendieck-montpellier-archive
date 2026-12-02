# How the run worked: Q82_13_82_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_13_82_067

Page: cote 82, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:12:35 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-02 12:13:11 UTC  CROP  P01 P01_c01.jpg scan_box=462,139,1058,247 size=700x127
2026-12-02 12:13:11 UTC  CROP  P02 P02_c01.jpg scan_box=1118,245,1322,329 size=700x288
2026-12-02 12:13:12 UTC  CROP  P03 P03_c01.jpg scan_box=839,324,1406,434 size=700x136
2026-12-02 12:13:12 UTC  CROP  P05 P05_c01.jpg scan_box=551,440,704,548 size=700x494
2026-12-02 12:13:12 UTC  CROP  P06 P06_c01.jpg scan_box=477,558,744,668 size=700x288
2026-12-02 12:13:12 UTC  CROP  P06 P06_c02.jpg scan_box=987,548,1503,706 size=700x214
2026-12-02 12:13:12 UTC  CROP  P07 P07_c01.jpg scan_box=673,882,955,979 size=700x241
2026-12-02 12:13:13 UTC  CROP  P07 P07_c02.jpg scan_box=1076,1030,1665,1152 size=700x145
2026-12-02 12:13:13 UTC  CROP  P07 P07_c03.jpg scan_box=1060,1177,1581,1357 size=700x242
2026-12-02 12:13:13 UTC  CROP  P08 P08_c01.jpg scan_box=697,1470,1227,1592 size=700x161
2026-12-02 12:13:13 UTC  CROP  P08 P08_c02.jpg scan_box=674,1601,1185,1713 size=700x153
2026-12-02 12:13:14 UTC  CROP  P09 P09_c01.jpg scan_box=662,1718,1334,1844 size=700x131
2026-12-02 12:13:14 UTC  CROP  P09 P09_c02.jpg scan_box=688,1843,1201,1959 size=700x158
2026-12-02 12:13:14 UTC  CROP  P10 P10_c01.jpg scan_box=1122,2157,1393,2296 size=700x359
2026-12-02 12:14:43 UTC  CROP  P09 P09_c03.jpg scan_box=1183,1843,1568,1955 size=700x204
2026-12-02 12:15:14 UTC  READINGS  places=10 letters=20 seen_sha256=26e02ef2da6a9285394fa6c001069f1539e07d32aaf929334c19e1c7dc56e4c8
2026-12-02 12:18:56 UTC  APPLY  places=10 changed=4 page_sha256=dc05430efee59815f6ac24cf1c2c6a7ca39ecf0689edffddb1faaca77369218b answers_sha256=2a3a9a9f9bb2913af9be0ceb8d062f78cde6dddcde158149e738e06b0a4bd917 unknown_commands=0
2026-12-02 12:18:56 UTC  DONE  all conditions hold
2026-12-02 12:56:34 UTC  DONE  all conditions hold
```
