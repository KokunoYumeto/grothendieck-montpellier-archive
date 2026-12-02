# How the run worked: Q73_01_73_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_01_73_004

Page: cote 73, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:32 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=4
2026-12-02 11:48:01 UTC  CROP  P01 P01_c01.jpg scan_box=161,185,416,274 size=700x244
2026-12-02 11:48:02 UTC  CROP  P02 P02_c01.jpg scan_box=914,88,1007,166 size=700x587
2026-12-02 11:48:02 UTC  CROP  P03 P03_c01.jpg scan_box=1031,510,1544,621 size=700x151 on=G02
2026-12-02 11:48:02 UTC  CROP  P03 P03_c02.jpg scan_box=956,285,1439,482 size=700x286
2026-12-02 11:48:02 UTC  CROP  P04 P04_c01.jpg scan_box=468,674,725,772 size=700x267
2026-12-02 11:48:02 UTC  CROP  P04 P04_c02.jpg scan_box=711,671,1136,783 size=700x184
2026-12-02 11:48:02 UTC  CROP  P04 P04_c03.jpg scan_box=523,785,1383,879 size=700x77
2026-12-02 11:48:38 UTC  READINGS  places=4 letters=8 seen_sha256=eccb4290f8bb19b583474857641e465dffc4ff869d4143a197ac1fefdf524987
2026-12-02 11:49:51 UTC  APPLY  places=4 changed=2 page_sha256=680446e3375ebfbb91be9867a965a35cbb7d602f2de687880b1c4f55606c5d40 answers_sha256=9b1c6816476a666a9738bd1bcfe3d87db4482c7c0fbaa6ddc18b75fd3405ce1d unknown_commands=0
2026-12-02 11:49:51 UTC  DONE  all conditions hold
2026-12-02 12:12:27 UTC  DONE  all conditions hold
```
