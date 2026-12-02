# How the run worked: Q119_02_119_249

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_02_119_249

Page: cote 119, scan 249. Written by tools/done.py from out/progress.log, 2026-12-02 19:41:36 UTC.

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
| a letter | 5 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-02 19:28:42 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=7
2026-12-02 19:29:16 UTC  CROP  P01 P01_c01.jpg scan_box=1443,1043,1556,1100 size=700x353
2026-12-02 19:29:16 UTC  CROP  P03 P03_c01.jpg scan_box=1388,1560,1606,1615 size=700x177
2026-12-02 19:29:17 UTC  CROP  P03 P03_c02.jpg scan_box=331,1606,463,1664 size=700x308
2026-12-02 19:29:17 UTC  CROP  P04 P04_c01.jpg scan_box=1483,1665,1571,1718 size=700x422
2026-12-02 19:29:17 UTC  CROP  P04 P04_c02.jpg scan_box=329,1716,466,1767 size=700x261
2026-12-02 19:29:18 UTC  CROP  P05 P05_c01.jpg scan_box=1031,1770,1154,1821 size=700x290
2026-12-02 19:29:18 UTC  CROP  P06 P06_c01.jpg scan_box=1129,1774,1176,1814 size=700x596
2026-12-02 19:29:18 UTC  CROP  P07 P07_c01.jpg scan_box=1157,1764,1207,1807 size=700x602
2026-12-02 19:30:04 UTC  READINGS  places=6 letters=12 seen_sha256=34c1da7310f311c60f8b1fd113778a3782ed29c75fd19db599ad86ff68c43543
2026-12-02 19:31:36 UTC  APPLY  places=6 changed=5 page_sha256=653c350d045a32caef20e67970592feb0b35f50ae90d16b78cd553b698faef87 answers_sha256=f1ec547890933455f80bd6e6f7dc10ddac6a2116d53775e38517655e422405cc unknown_commands=0
2026-12-02 19:31:37 UTC  DONE  all conditions hold
2026-12-02 19:41:36 UTC  DONE  all conditions hold
```
