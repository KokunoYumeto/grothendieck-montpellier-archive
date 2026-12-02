# How the run worked: Q149s_06_149_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_06_149_086

Page: cote 149, scan 86. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:45:38 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=15
2026-12-02 15:46:50 UTC  CROP  P01 P01_c01.jpg scan_box=1296,70,1467,156 size=700x352
2026-12-02 15:46:50 UTC  CROP  P02 P02_c01.jpg scan_box=785,202,985,293 size=700x318
2026-12-02 15:46:50 UTC  CROP  P03 P03_c01.jpg scan_box=872,295,1064,376 size=700x295
2026-12-02 15:46:50 UTC  CROP  P04 P04_c01.jpg scan_box=1113,538,1234,607 size=700x399
2026-12-02 15:46:51 UTC  CROP  P05 P05_c01.jpg scan_box=949,662,1074,746 size=700x470
2026-12-02 15:46:51 UTC  CROP  P07 P07_c01.jpg scan_box=914,1122,1247,1236 size=700x240
2026-12-02 15:46:51 UTC  CROP  X01 X01_c01.jpg scan_box=816,1258,1338,1381 size=700x165 on=G03
2026-12-02 15:46:51 UTC  CROP  X02 X02_c01.jpg scan_box=319,1597,399,1643 size=700x402 on=G04
2026-12-02 15:46:52 UTC  CROP  P02 P02_c02.jpg scan_box=1269,180,1539,257 size=700x200
2026-12-02 15:47:57 UTC  READINGS  places=7 letters=13 seen_sha256=24c072d3d89f3fd05e30aa952fd2a2da192635489a28609d9f5ce2fdbf7a4e77
2026-12-02 15:49:58 UTC  APPLY  places=7 changed=4 page_sha256=d375e80445ccc66de10c3fdb770c7ce08758a24312dc1b116ab83b4a7b64909d answers_sha256=0d3b016746d531d500f0ddc8bfc22cb815e23b574449f1ec017196af2cb80acb unknown_commands=0
2026-12-02 15:49:58 UTC  DONE  all conditions hold
```
