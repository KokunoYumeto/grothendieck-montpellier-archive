# How the run worked: Q107_03_107_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_03_107_003

Page: cote 107, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 19:36:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:29:03 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=3
2026-12-02 19:30:45 UTC  CROP  P02 P02_c01.jpg scan_box=805,257,1297,420 size=700x232
2026-12-02 19:30:46 UTC  CROP  P03 P03_c01.jpg scan_box=963,1583,1640,1726 size=700x148
2026-12-02 19:30:46 UTC  CROP  P04 P04_c01.jpg scan_box=1531,107,2071,327 size=700x285 on=G02
2026-12-02 19:30:47 UTC  CROP  P05 P05_c01.jpg scan_box=37,778,738,905 size=700x127 on=G03
2026-12-02 19:30:47 UTC  CROP  P06 P06_c01.jpg scan_box=92,2423,339,2887 size=373x700 on=G03
2026-12-02 19:30:48 UTC  CROP  P08 P08_c01.jpg scan_box=334,2271,741,2738 size=610x700 on=G03
2026-12-02 19:31:37 UTC  CROP  P03 P03_c02.jpg scan_box=1545,899,2227,1054 size=700x159
2026-12-02 19:32:20 UTC  READINGS  places=6 letters=8 seen_sha256=4ce2511a3a1671f12eedb89337ccbbeb1cf285404446685459e54e44f62bdda2
2026-12-02 19:33:27 UTC  CROP  P06 P06_c02.jpg scan_box=1778,1568,2225,1804 size=700x370 on=G03
2026-12-02 19:33:28 UTC  CROP  P04 P04_c02.jpg scan_box=2043,301,2236,463 size=700x588 on=page.jpg
2026-12-02 19:35:31 UTC  APPLY-STOPPED  rows P03 and P06 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 19:36:22 UTC  APPLY  places=6 changed=3 page_sha256=f433256f6bcd909876388fd92cabc1be2cd40057f2728fc9b29e2c4d0f7bab28 answers_sha256=eb6b79fb5e3cceb63aacf8b5939d793ee29ac1e22f06bb38fdc2e68e703dc99a unknown_commands=0
2026-12-02 19:36:22 UTC  DONE  all conditions hold
```
