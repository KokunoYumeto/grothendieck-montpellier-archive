# How the run worked: P84_07_84_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_07_84_038

Page: cote 84, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 08:24:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:55 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=15
2026-12-02 08:21:02 UTC  CROP  P01 P01_c01.jpg scan_box=251,62,517,182 size=700x316
2026-12-02 08:21:02 UTC  CROP  P02 P02_c01.jpg scan_box=399,178,503,286 size=674x700
2026-12-02 08:21:02 UTC  CROP  P03 P03_c01.jpg scan_box=639,205,766,326 size=700x667
2026-12-02 08:21:02 UTC  CROP  P05 P05_c01.jpg scan_box=822,454,981,569 size=700x506
2026-12-02 08:21:02 UTC  CROP  P05 P05_c02.jpg scan_box=1057,453,1271,529 size=700x249
2026-12-02 08:21:03 UTC  CROP  P05 P05_c03.jpg scan_box=1402,506,1584,576 size=700x269
2026-12-02 08:21:03 UTC  CROP  P08 P08_c01.jpg scan_box=657,1126,769,1200 size=700x462
2026-12-02 08:21:03 UTC  CROP  P14 P14_c01.jpg scan_box=405,2007,726,2093 size=700x188
2026-12-02 08:21:03 UTC  CROP  P15 P15_c01.jpg scan_box=700,2115,981,2200 size=700x212
2026-12-02 08:21:53 UTC  CROP  P04 P04_c01.jpg scan_box=936,211,1116,309 size=700x381
2026-12-02 08:22:37 UTC  READINGS  places=8 letters=15 seen_sha256=f3060017d765a413e98c5773807b135a05c003911ce3183d7f29742ae251359b
2026-12-02 08:24:03 UTC  APPLY  places=8 changed=3 page_sha256=728744e010526a7a9b24d7a18e3192f2b4387e3fdbce5bccf33e440cacc660ab answers_sha256=d908fbb804a4eda7c38ac5c936e156b2bbbdb2d6e57dc063e7e701b5b131465a unknown_commands=0
2026-12-02 08:24:03 UTC  DONE  all conditions hold
```
