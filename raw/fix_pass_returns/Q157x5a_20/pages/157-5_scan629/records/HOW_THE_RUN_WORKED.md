# How the run worked: Q157x5a_20_157-5_629

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_20_157-5_629

Page: cote 157-5, scan 629. Written by tools/done.py from out/progress.log, 2026-12-03 18:51:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:45:49 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=27
2026-12-03 18:46:59 UTC  CROP  P02 P02_c01.jpg scan_box=857,16,1382,105 size=700x119
2026-12-03 18:46:59 UTC  CROP  P04 P04_c01.jpg scan_box=795,164,957,248 size=700x363
2026-12-03 18:47:00 UTC  CROP  P08 P08_c01.jpg scan_box=1340,480,1520,606 size=700x490
2026-12-03 18:47:00 UTC  CROP  P09 P09_c01.jpg scan_box=770,609,913,718 size=700x534
2026-12-03 18:47:01 UTC  CROP  P15 P15_c01.jpg scan_box=1026,1280,1370,1413 size=700x271
2026-12-03 18:47:01 UTC  CROP  P20 P20_c01.jpg scan_box=253,1677,696,1812 size=700x213
2026-12-03 18:47:01 UTC  CROP  P21 P21_c01.jpg scan_box=933,1609,1074,1719 size=700x546
2026-12-03 18:47:02 UTC  CROP  P24 P24_c01.jpg scan_box=694,1919,785,2012 size=685x700
2026-12-03 18:47:02 UTC  CROP  P26 P26_c01.jpg scan_box=302,2051,533,2149 size=700x297
2026-12-03 18:47:03 UTC  CROP  P26 P26_c02.jpg scan_box=665,1983,1031,2104 size=700x231
2026-12-03 18:47:03 UTC  CROP  P27 P27_c01.jpg scan_box=694,2118,1186,2255 size=700x195
2026-12-03 18:47:04 UTC  CROP  P27 P27_c02.jpg scan_box=1344,2093,1646,2210 size=700x271
2026-12-03 18:48:28 UTC  READINGS  places=10 letters=10 seen_sha256=31920336c15cf6b8ce00bd36ed55f4da20117a9c74318928a5b2b8450d298121
2026-12-03 18:49:42 UTC  CROP  X01 X01_c01.jpg scan_box=1410,1035,1636,1146 size=700x344 on=G02
2026-12-03 18:49:42 UTC  CROP  X02 X02_c01.jpg scan_box=235,410,490,494 size=700x231 on=G01
2026-12-03 18:49:42 UTC  CROP  X03 X03_c01.jpg scan_box=668,1473,940,1593 size=700x309 on=G03
2026-12-03 18:51:22 UTC  APPLY  places=10 changed=7 page_sha256=fe39f668407736d6cae3c139a245577dd48f4c8f8923f87ffe4fea6fb82cdc1e answers_sha256=16a034667f969b6c4817d5f22152f8740ea01fd96bafd88e84090a67542486d1 unknown_commands=0
2026-12-03 18:51:22 UTC  DONE  all conditions hold
2026-12-03 18:51:57 UTC  DONE  all conditions hold
```
