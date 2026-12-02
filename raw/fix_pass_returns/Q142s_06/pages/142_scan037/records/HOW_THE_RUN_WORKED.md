# How the run worked: Q142s_06_142_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_06_142_037

Page: cote 142, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:41:19 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=14
2026-12-02 15:42:40 UTC  CROP  P01 P01_c01.jpg scan_box=819,130,963,218 size=700x428
2026-12-02 15:42:40 UTC  CROP  P03 P03_c01.jpg scan_box=887,539,1338,655 size=700x180
2026-12-02 15:42:40 UTC  CROP  P04 P04_c01.jpg scan_box=776,662,905,727 size=700x353
2026-12-02 15:42:40 UTC  CROP  P05 P05_c01.jpg scan_box=896,763,1117,857 size=700x298
2026-12-02 15:42:40 UTC  CROP  P08 P08_c01.jpg scan_box=291,1249,507,1363 size=700x369
2026-12-02 15:42:40 UTC  CROP  P09 P09_c01.jpg scan_box=992,1195,1253,1295 size=700x268
2026-12-02 15:42:41 UTC  CROP  P10 P10_c01.jpg scan_box=579,1320,842,1483 size=700x434
2026-12-02 15:42:41 UTC  CROP  P21 P21_c01.jpg scan_box=31,2075,291,2338 size=692x700 on=page.jpg
2026-12-02 15:42:41 UTC  CROP  P22 P22_c01.jpg scan_box=1293,7,1672,454 size=594x700 on=page.jpg
2026-12-02 15:42:41 UTC  CROP  P23 P23_c01.jpg scan_box=15,7,470,637 size=506x700 on=page.jpg
2026-12-02 15:43:14 UTC  CROP  P07 P07_c01.jpg scan_box=303,1016,718,1165 size=700x251
2026-12-02 15:43:14 UTC  CROP  P01 P01_c02.jpg scan_box=767,14,865,121 size=641x700
2026-12-02 15:44:11 UTC  CROP  P22 P22_c02.jpg scan_box=1480,191,1668,406 size=612x700 on=page.jpg
2026-12-02 15:45:42 UTC  READINGS  places=11 letters=13 seen_sha256=62b46ed4214def6690b371d5c53f02283d7ca6aa7e519aa5ee10bfe895e71327
2026-12-02 15:49:16 UTC  APPLY  places=11 changed=9 page_sha256=e0c6cf79efad627100f0a5ff57046d5cd3c5efe680e86c52ea0a14016a41014f answers_sha256=1d8e931538fb86b298d6cdbbc022b15aa37476a7cfa721610c1178cc1afb7c4c unknown_commands=0
2026-12-02 15:49:16 UTC  DONE  all conditions hold
```
