# How the run worked: Q86_03_86_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_03_86_017

Page: cote 86, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:01 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=11
2026-12-02 12:02:03 UTC  CROP  P01 P01_c01.jpg scan_box=1208,140,1508,264 size=700x289
2026-12-02 12:02:03 UTC  CROP  P05 P05_c01.jpg scan_box=807,392,1088,485 size=700x232
2026-12-02 12:02:04 UTC  CROP  P07 P07_c01.jpg scan_box=306,741,398,828 size=700x662
2026-12-02 12:02:04 UTC  CROP  P09 P09_c01.jpg scan_box=1314,703,1490,824 size=700x481
2026-12-02 12:02:04 UTC  CROP  P10 P10_c01.jpg scan_box=829,1178,1253,1359 size=700x299
2026-12-02 12:02:04 UTC  CROP  P10 P10_c02.jpg scan_box=1285,1200,1657,1326 size=700x237
2026-12-02 12:02:04 UTC  CROP  P11 P11_c01.jpg scan_box=936,1489,1432,1676 size=700x264
2026-12-02 12:03:10 UTC  CROP  X01 X01_c01.jpg scan_box=1428,615,1552,736 size=700x683 on=G02
2026-12-02 12:03:10 UTC  CROP  P10 P10_c03.jpg scan_box=1303,1199,1453,1311 size=700x523
2026-12-02 12:03:37 UTC  READINGS  places=6 letters=11 seen_sha256=74d95c3ea3ad05a91caf741152952af76fd2c6ba914caf467309da717f624839
2026-12-02 12:05:05 UTC  APPLY  places=6 changed=4 page_sha256=654a3f8a80a1b3f9076c48bb606ae13153567b48bb4e986f2e9491984e64c7d4 answers_sha256=8d79e568632335daa01dced62aa8dd1ac55469f78b7d1e186bf8c7a50bdcf0e8 unknown_commands=0
2026-12-02 12:05:05 UTC  DONE  all conditions hold
2026-12-02 12:19:12 UTC  DONE  all conditions hold
```
