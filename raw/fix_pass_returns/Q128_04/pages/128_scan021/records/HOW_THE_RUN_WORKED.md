# How the run worked: Q128_04_128_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_04_128_021

Page: cote 128, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 19:36:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:25:31 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=13
2026-12-02 19:26:48 UTC  CROP  P01 P01_c01.jpg scan_box=605,173,922,265 size=700x203
2026-12-02 19:26:48 UTC  CROP  P01 P01_c02.jpg scan_box=1005,179,1326,266 size=700x190
2026-12-02 19:26:49 UTC  CROP  P02 P02_c01.jpg scan_box=393,246,442,304 size=591x700
2026-12-02 19:26:49 UTC  CROP  P03 P03_c01.jpg scan_box=678,292,988,377 size=700x192
2026-12-02 19:26:49 UTC  CROP  P03 P03_c02.jpg scan_box=1066,279,1402,386 size=700x223
2026-12-02 19:26:50 UTC  CROP  P04 P04_c01.jpg scan_box=491,560,751,649 size=700x240
2026-12-02 19:26:50 UTC  CROP  P04 P04_c02.jpg scan_box=843,564,1193,825 size=700x522
2026-12-02 19:26:50 UTC  CROP  P05 P05_c01.jpg scan_box=798,853,1077,949 size=700x241
2026-12-02 19:26:51 UTC  CROP  P07 P07_c01.jpg scan_box=295,1363,577,1472 size=700x271
2026-12-02 19:26:51 UTC  CROP  P09 P09_c01.jpg scan_box=293,1546,769,1669 size=700x181
2026-12-02 19:26:52 UTC  CROP  P10 P10_c01.jpg scan_box=898,1530,1133,1618 size=700x262 on=G04
2026-12-02 19:26:52 UTC  CROP  P13 P13_c01.jpg scan_box=334,1835,772,1934 size=700x158
2026-12-02 19:28:31 UTC  READINGS  places=8 letters=15 seen_sha256=2b434a957b74698b7cf60574cc8b29ded7efb20ee1566ee7b4ddff585abbca75
2026-12-02 19:31:02 UTC  CROP  P13 P13_c02.jpg scan_box=480,1844,594,1928 size=700x516
2026-12-02 19:35:06 UTC  APPLY  places=8 changed=1 page_sha256=43d00de3c699aa2176c1055aab440be25be28d03625284879b36f8a6258a65e9 answers_sha256=5603133e22b892bfb048badaad9e02abc1e70ca337528ac4a5d5935ce4881156 unknown_commands=0
2026-12-02 19:35:07 UTC  DONE  all conditions hold
2026-12-02 19:36:28 UTC  DONE  all conditions hold
```
