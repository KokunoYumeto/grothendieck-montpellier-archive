# How the run worked: Q91_05_91_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_05_91_038

Page: cote 91, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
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
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:10:33 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=8
2026-12-02 12:11:41 UTC  CROP  P02 P02_c01.jpg scan_box=1008,203,1096,308 size=587x700
2026-12-02 12:11:41 UTC  CROP  P03 P03_c01.jpg scan_box=1441,194,1606,313 size=700x505 on=page.jpg
2026-12-02 12:11:42 UTC  CROP  P04 P04_c01.jpg scan_box=1517,187,1667,309 size=700x569 on=page.jpg
2026-12-02 12:11:42 UTC  CROP  P08 P08_c01.jpg scan_box=730,883,1079,985 size=700x205
2026-12-02 12:12:08 UTC  READINGS  places=4 letters=8 seen_sha256=8b79cb0ab5349b63e8f30957709e4e2293346103c453ffe9367c422a776a0e14
2026-12-02 12:13:27 UTC  CROP  X01 X01_c01.jpg scan_box=242,102,503,589 size=375x700 on=G01
2026-12-02 12:13:27 UTC  CROP  X02 X02_c01.jpg scan_box=824,104,996,192 size=700x358 on=G01
2026-12-02 12:14:30 UTC  APPLY  places=4 changed=4 page_sha256=e6b439e0e65a7f4ae6bebe8f49f15a9e66521cbf27e46ddc8cebcd96f1e52b4d answers_sha256=954e962f004f0bcb40a25bff175b3092d3fcaa58700859bf09e02d01cbcdf131 unknown_commands=0
2026-12-02 12:14:30 UTC  DONE  all conditions hold
2026-12-02 12:18:08 UTC  DONE  all conditions hold
```
