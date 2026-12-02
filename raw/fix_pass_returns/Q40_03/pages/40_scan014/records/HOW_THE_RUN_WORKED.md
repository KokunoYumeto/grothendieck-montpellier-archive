# How the run worked: Q40_03_40_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_03_40_014

Page: cote 40, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 19:04:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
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
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 18:52:17 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=7
2026-12-02 18:53:11 UTC  CROP  P01 P01_c01.jpg scan_box=141,35,202,162 size=336x700
2026-12-02 18:53:11 UTC  CROP  P02 P02_c01.jpg scan_box=219,40,318,106 size=700x467
2026-12-02 18:53:12 UTC  CROP  P04 P04_c01.jpg scan_box=1051,681,1211,838 size=700x687
2026-12-02 18:53:13 UTC  CROP  P04 P04_c02.jpg scan_box=1281,406,1487,567 size=700x547
2026-12-02 18:53:13 UTC  CROP  P05 P05_c01.jpg scan_box=248,1129,336,1204 size=700x597
2026-12-02 18:53:14 UTC  CROP  P06 P06_c01.jpg scan_box=360,1118,614,1205 size=700x240
2026-12-02 18:53:14 UTC  CROP  P07 P07_c01.jpg scan_box=715,1709,1140,1787 size=700x128
2026-12-02 18:53:15 UTC  CROP  P07 P07_c02.jpg scan_box=136,1559,401,1715 size=700x412
2026-12-02 18:54:26 UTC  READINGS  places=6 letters=12 seen_sha256=4a9022562988aad9ea00a36f063c4ed837d030a987d18fe21bd1b557726250df
2026-12-02 18:55:35 UTC  APPLY  places=6 changed=2 page_sha256=c7dbca109408dad7f0f56750e943996b511a2bb988c5c78c6a521bf6360bc11f answers_sha256=0c8c5c3da2a1c6c4f2a25d2908a4b1d278f48446b55233861c3194a1666b60ae unknown_commands=0
2026-12-02 18:55:36 UTC  DONE  all conditions hold
2026-12-02 19:04:22 UTC  DONE  all conditions hold
```
