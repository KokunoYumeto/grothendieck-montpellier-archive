# How the run worked: Q157x1_30_157-1_151

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_30_157-1_151

Page: cote 157-1, scan 151. Written by tools/done.py from out/progress.log, 2026-12-03 14:59:44 UTC.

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
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:54:56 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=21
2026-12-03 14:55:55 UTC  CROP  P01 P01_c01.jpg scan_box=481,261,654,374 size=700x457
2026-12-03 14:55:55 UTC  CROP  P01 P01_c02.jpg scan_box=1235,249,1526,348 size=700x238
2026-12-03 14:55:55 UTC  CROP  P03 P03_c01.jpg scan_box=1247,355,1387,425 size=700x350
2026-12-03 14:55:55 UTC  CROP  P07 P07_c01.jpg scan_box=982,964,1274,1057 size=700x223
2026-12-03 14:55:55 UTC  CROP  P08 P08_c01.jpg scan_box=876,1093,1048,1161 size=700x277
2026-12-03 14:55:56 UTC  CROP  P09 P09_c01.jpg scan_box=1349,1064,1561,1131 size=700x221
2026-12-03 14:55:56 UTC  CROP  P10 P10_c01.jpg scan_box=554,1206,740,1297 size=700x342
2026-12-03 14:55:56 UTC  CROP  P15 P15_c01.jpg scan_box=667,1397,964,1507 size=700x259
2026-12-03 14:55:56 UTC  CROP  P16 P16_c01.jpg scan_box=549,1511,791,1657 size=700x422
2026-12-03 14:55:56 UTC  CROP  P17 P17_c01.jpg scan_box=480,1653,747,1782 size=700x338
2026-12-03 14:55:57 UTC  CROP  P17 P17_c02.jpg scan_box=981,1592,1551,1733 size=700x173
2026-12-03 14:55:57 UTC  CROP  P18 P18_c01.jpg scan_box=1017,1756,1286,1849 size=700x242
2026-12-03 14:57:00 UTC  READINGS  places=10 letters=10 seen_sha256=8315e046363545fe383b91e81f8924a3fc4398482ea28acb195b086839b09271
2026-12-03 14:57:57 UTC  CROP  P01 P01_c03.jpg scan_box=776,72,1032,167 size=700x260
2026-12-03 14:57:57 UTC  CROP  X01 X01_c01.jpg scan_box=645,723,739,786 size=700x469 on=G02
2026-12-03 14:57:57 UTC  CROP  P21 P21_c01.jpg scan_box=896,2053,1287,2154 size=700x181 on=G04
2026-12-03 14:59:44 UTC  APPLY  places=10 changed=10 page_sha256=f1acfbcee9dbfe4ae3efb1cd7690d833c710e28dae32eb2061bd540b1de68903 answers_sha256=f3fd3bd4ee7349736f113d0c4b9a811b68d990ab4157029986d4de993bb912a0 unknown_commands=0
2026-12-03 14:59:44 UTC  DONE  all conditions hold
```
