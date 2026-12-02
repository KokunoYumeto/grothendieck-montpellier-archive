# How the run worked: Q23_06_23_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_06_23_052

Page: cote 23, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:31:41 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=4
2026-12-02 19:32:16 UTC  CROP  P01 P01_c01.jpg scan_box=508,256,673,311 size=700x233
2026-12-02 19:32:17 UTC  CROP  P02 P02_c01.jpg scan_box=110,342,378,507 size=700x431
2026-12-02 19:32:17 UTC  CROP  P02 P02_c02.jpg scan_box=113,504,376,668 size=700x437
2026-12-02 19:32:18 UTC  CROP  P03 P03_c01.jpg scan_box=883,641,976,712 size=700x534
2026-12-02 19:32:19 UTC  CROP  P04 P04_c01.jpg scan_box=170,846,472,933 size=700x202
2026-12-02 19:32:42 UTC  READINGS  places=4 letters=8 seen_sha256=8464854398d44f406a71bc44b47ec898922ac98828669097723bacafacd14375
2026-12-02 19:33:24 UTC  APPLY  places=4 changed=3 page_sha256=64a0cb3e96b9c1fca2f2e026893e4451739ab15789a41ad24aec1ef5180be38c answers_sha256=de0217a76b28ebf186adb458f8c8a4acfca14f0f611bd34858e675d340d0d725 unknown_commands=0
2026-12-02 19:33:25 UTC  DONE  all conditions hold
2026-12-02 19:42:14 UTC  DONE  all conditions hold
```
