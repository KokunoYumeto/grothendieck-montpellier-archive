# How the run worked: Q73_01_73_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_01_73_007

Page: cote 73, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:27 UTC.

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
| a letter | 3 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:06:47 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=6
2026-12-02 12:07:56 UTC  CROP  P01 P01_c01.jpg scan_box=298,71,441,150 size=700x387
2026-12-02 12:07:56 UTC  CROP  P02 P02_c01.jpg scan_box=1171,162,1313,245 size=700x409
2026-12-02 12:07:56 UTC  CROP  P03 P03_c01.jpg scan_box=288,226,395,286 size=700x393
2026-12-02 12:07:56 UTC  CROP  P04 P04_c01.jpg scan_box=1438,265,1659,370 size=700x333
2026-12-02 12:07:56 UTC  CROP  P06 P06_c01.jpg scan_box=549,541,756,649 size=700x365
2026-12-02 12:07:57 UTC  CROP  P06 P06_c02.jpg scan_box=267,719,911,880 size=700x175 on=page.jpg
2026-12-02 12:07:57 UTC  CROP  X01 X01_c01.jpg scan_box=67,907,619,1347 size=700x558 on=page.jpg
2026-12-02 12:07:57 UTC  CROP  X01 X01_c02.jpg scan_box=619,867,1314,1235 size=700x371 on=page.jpg
2026-12-02 12:08:57 UTC  READINGS  places=5 letters=10 seen_sha256=3eeec4a40ca2599fa31f41a4ae128a8e373cf51cb5b1bf242386a0aa3254d130
2026-12-02 12:10:43 UTC  APPLY  places=5 changed=1 page_sha256=265018db7a414f25a9e8c298bc14969f6df92399b0c9b19a93b94d9c8458b238 answers_sha256=53e6c54be435478c8ada642dfc8e917594a64e9389ac631bf81ce9dc383569c5 unknown_commands=0
2026-12-02 12:10:43 UTC  DONE  all conditions hold
2026-12-02 12:12:27 UTC  DONE  all conditions hold
```
