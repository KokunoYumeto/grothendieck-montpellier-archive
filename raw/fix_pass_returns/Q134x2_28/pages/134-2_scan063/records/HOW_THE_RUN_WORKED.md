# How the run worked: Q134x2_28_134-2_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_28_134-2_063

Page: cote 134-2, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 18:23:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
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
2026-12-03 18:10:24 UTC  PLACES  places=7 pictures=7 his=2 placed_by_map=29
2026-12-03 18:11:14 UTC  CROP  P05 P05_c01.jpg scan_box=1340,475,1524,540 size=700x247
2026-12-03 18:11:14 UTC  CROP  P11 P11_c01.jpg scan_box=599,802,703,866 size=700x431
2026-12-03 18:11:14 UTC  CROP  P11 P11_c02.jpg scan_box=1130,802,1241,880 size=700x492
2026-12-03 18:11:14 UTC  CROP  P14 P14_c01.jpg scan_box=1214,1290,1287,1356 size=700x633
2026-12-03 18:11:15 UTC  CROP  P18 P18_c01.jpg scan_box=1436,1276,1588,1349 size=700x336
2026-12-03 18:11:15 UTC  CROP  P24 P24_c01.jpg scan_box=256,1818,347,1881 size=700x485
2026-12-03 18:11:15 UTC  CROP  P25 P25_c01.jpg scan_box=667,1808,772,1892 size=700x560
2026-12-03 18:11:15 UTC  CROP  P26 P26_c01.jpg scan_box=772,1813,855,1890 size=700x649
2026-12-03 18:11:15 UTC  CROP  P09 P09_c01.jpg scan_box=643,601,715,682 size=622x700 on=G02
2026-12-03 18:11:48 UTC  READINGS  places=7 letters=13 seen_sha256=8dae4e38e81145497a5b4d165615b5d413a38697878ceaa012ad08966d571f49
2026-12-03 18:12:44 UTC  CROP  P31 P31_c01.jpg scan_box=31,1779,269,1894 size=700x338 on=page.jpg
2026-12-03 18:13:35 UTC  APPLY  places=7 changed=4 page_sha256=1101d31d0db0940312386414d88550155ef6605de694b1745a8da6d13e2f1138 answers_sha256=7dea97cdc0b5a28d5cbad88aa52d52e28ade8dd1167872b0e3faca80e0b77ec5 unknown_commands=0
2026-12-03 18:13:35 UTC  DONE  all conditions hold
2026-12-03 18:23:37 UTC  DONE  all conditions hold
```
