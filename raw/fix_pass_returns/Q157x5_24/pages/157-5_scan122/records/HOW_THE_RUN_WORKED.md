# How the run worked: Q157x5_24_157-5_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_24_157-5_122

Page: cote 157-5, scan 122. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:04 UTC.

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
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:34:18 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=24
2026-12-03 18:34:57 UTC  CROP  P01 P01_c01.jpg scan_box=316,147,396,203 size=700x490
2026-12-03 18:34:58 UTC  CROP  P02 P02_c01.jpg scan_box=1006,95,1280,192 size=700x248
2026-12-03 18:34:58 UTC  CROP  P04 P04_c01.jpg scan_box=1068,230,1232,330 size=700x427
2026-12-03 18:34:58 UTC  CROP  P04 P04_c02.jpg scan_box=1214,219,1547,315 size=700x202
2026-12-03 18:34:58 UTC  CROP  P07 P07_c01.jpg scan_box=1105,499,1484,596 size=700x179
2026-12-03 18:34:58 UTC  CROP  P11 P11_c01.jpg scan_box=1240,1093,1502,1186 size=700x248
2026-12-03 18:34:59 UTC  CROP  P12 P12_c01.jpg scan_box=650,1258,799,1339 size=700x381
2026-12-03 18:34:59 UTC  CROP  P14 P14_c01.jpg scan_box=229,1607,505,1760 size=700x388
2026-12-03 18:34:59 UTC  CROP  P17 P17_c01.jpg scan_box=227,1905,482,2010 size=700x288
2026-12-03 18:36:12 UTC  CROP  P07 P07_c02.jpg scan_box=1115,518,1189,587 size=700x653
2026-12-03 18:36:27 UTC  READINGS  places=8 letters=8 seen_sha256=5ec3e5e60f5289cd5fd3ca76a023672fa0850f253a2b67f99a691f50ea1cce68
2026-12-03 18:37:36 UTC  CROP  X01 X01_c01.jpg scan_box=1367,893,1458,1003 size=579x700 on=G02
2026-12-03 18:39:04 UTC  APPLY  places=8 changed=8 page_sha256=748e4e14021df21746a22e7c0ab3f812bb07ac89e71f83458d75b12affed5eab answers_sha256=db1048e453c358b9982c03dad4816d1eb9ba5331c79e16cd64541e878e44aed3 unknown_commands=0
2026-12-03 18:39:04 UTC  DONE  all conditions hold
2026-12-03 18:49:04 UTC  DONE  all conditions hold
```
