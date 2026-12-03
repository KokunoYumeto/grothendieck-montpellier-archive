# How the run worked: Q157x5_81_157-5_405

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_81_157-5_405

Page: cote 157-5, scan 405. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 14 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P03 (none (G01 x0.79)).

## The log

```
2026-12-03 15:28:18 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=23
2026-12-03 15:29:40 UTC  CROP  P01 P01_c01.jpg scan_box=788,116,926,193 size=700x391
2026-12-03 15:29:40 UTC  CROP  P05 P05_c01.jpg scan_box=233,357,645,457 size=700x170
2026-12-03 15:29:40 UTC  CROP  P07 P07_c01.jpg scan_box=422,455,745,519 size=700x139
2026-12-03 15:29:41 UTC  CROP  P08 P08_c01.jpg scan_box=547,502,730,645 size=700x547
2026-12-03 15:29:41 UTC  CROP  P09 P09_c01.jpg scan_box=248,661,447,755 size=700x331
2026-12-03 15:29:41 UTC  CROP  P10 P10_c01.jpg scan_box=672,631,778,741 size=675x700
2026-12-03 15:29:41 UTC  CROP  P11 P11_c01.jpg scan_box=1023,592,1168,719 size=700x613
2026-12-03 15:29:42 UTC  CROP  P12 P12_c01.jpg scan_box=788,800,1087,913 size=700x265
2026-12-03 15:29:42 UTC  CROP  P13 P13_c01.jpg scan_box=378,1074,810,1215 size=700x228
2026-12-03 15:29:42 UTC  CROP  P13 P13_c02.jpg scan_box=857,1134,1056,1276 size=700x499
2026-12-03 15:29:42 UTC  CROP  P14 P14_c01.jpg scan_box=1241,1269,1422,1354 size=700x329
2026-12-03 15:29:42 UTC  CROP  P15 P15_c01.jpg scan_box=846,1411,927,1492 size=700x700
2026-12-03 15:29:43 UTC  CROP  P16 P16_c01.jpg scan_box=982,1376,1323,1466 size=700x185
2026-12-03 15:29:43 UTC  CROP  P18 P18_c01.jpg scan_box=1312,1604,1478,1698 size=700x396
2026-12-03 15:29:43 UTC  CROP  P20 P20_c01.jpg scan_box=633,1854,949,1974 size=700x266 on=page.jpg
2026-12-03 15:29:43 UTC  CROP  P23 P23_c01.jpg scan_box=502,2145,1068,2285 size=700x173 on=page.jpg
2026-12-03 15:31:07 UTC  READINGS  places=16 letters=16 seen_sha256=66b6bdf3c0ba034b896f8a90bbe4a0327879f8593f6af7f19a205ce847c6abc9
2026-12-03 15:32:24 UTC  CROP  P13 P13_c03.jpg scan_box=1105,1103,1329,1167 size=700x200
2026-12-03 15:32:24 UTC  CROP  P21 P21_c01.jpg scan_box=1092,1890,1423,2030 size=700x296 on=page.jpg
2026-12-03 15:33:35 UTC  APPLY  places=16 changed=15 page_sha256=beff06fc9da7b7fe3611ce3a11c3d6e729d58e14f244b992499ab426aaa3024f answers_sha256=d7a31f877361cbe663969083a5c965a3b2345c333102ef85d8f1c30d02e9f62e unknown_commands=0
2026-12-03 15:33:36 UTC  DONE  all conditions hold
```
