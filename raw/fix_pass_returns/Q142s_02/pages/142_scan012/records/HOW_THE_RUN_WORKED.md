# How the run worked: Q142s_02_142_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_02_142_012

Page: cote 142, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:20 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=21
2026-12-02 15:49:16 UTC  CROP  P05 P05_c01.jpg scan_box=840,348,929,414 size=700x519
2026-12-02 15:49:16 UTC  CROP  P09 P09_c01.jpg scan_box=303,1030,490,1116 size=700x322
2026-12-02 15:49:16 UTC  CROP  P15 P15_c01.jpg scan_box=1241,1319,1440,1423 size=700x366 on=G03
2026-12-02 15:49:17 UTC  CROP  P16 P16_c01.jpg scan_box=265,1484,524,1605 size=700x327
2026-12-02 15:49:17 UTC  CROP  P18 P18_c01.jpg scan_box=429,1539,1198,1716 size=700x161
2026-12-02 15:49:17 UTC  CROP  P18 P18_c02.jpg scan_box=1148,1479,1666,1649 size=700x230
2026-12-02 15:49:17 UTC  CROP  P18 P18_c03.jpg scan_box=775,1634,1571,1798 size=700x144
2026-12-02 15:49:17 UTC  CROP  P22 P22_c01.jpg scan_box=33,1116,289,1284 size=700x459 on=G03
2026-12-02 15:49:17 UTC  CROP  P23 P23_c01.jpg scan_box=93,1703,762,1907 size=700x213 on=G03
2026-12-02 15:49:18 UTC  CROP  P25 P25_c01.jpg scan_box=35,2256,139,2342 size=700x579 on=G03
2026-12-02 15:50:35 UTC  READINGS  places=8 letters=10 seen_sha256=ad76a93f025963267fce7926d60dd9614b84f5bee711ade708935253d08079f9
2026-12-02 15:52:15 UTC  CROP  X01 X01_c01.jpg scan_box=270,1521,364,1596 size=700x559 on=G03
2026-12-02 15:53:08 UTC  APPLY  places=8 changed=8 page_sha256=84bec7f11c5e14d4855a4d97648e2a96feaa1fe76759d5f350db68cd173fb7ce answers_sha256=1a5f7a2fe64893248c4462494213fcd2bbdccbf478d9b090b9ee4e5303dae8d4 unknown_commands=0
2026-12-02 15:53:08 UTC  DONE  all conditions hold
```
