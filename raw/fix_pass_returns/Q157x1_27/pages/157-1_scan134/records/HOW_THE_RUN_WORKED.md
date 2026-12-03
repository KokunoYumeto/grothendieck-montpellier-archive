# How the run worked: Q157x1_27_157-1_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_27_157-1_134

Page: cote 157-1, scan 134. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:38:46 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=22
2026-12-03 20:39:16 UTC  CROP  P10 P10_c01.jpg scan_box=881,493,1084,590 size=700x334
2026-12-03 20:39:16 UTC  CROP  P13 P13_c01.jpg scan_box=1107,628,1352,715 size=700x249
2026-12-03 20:39:16 UTC  CROP  P14 P14_c01.jpg scan_box=893,862,1073,964 size=700x397
2026-12-03 20:39:16 UTC  CROP  P15 P15_c01.jpg scan_box=371,1434,497,1545 size=700x617
2026-12-03 20:39:16 UTC  CROP  P16 P16_c01.jpg scan_box=555,1424,702,1523 size=700x471
2026-12-03 20:39:17 UTC  CROP  P17 P17_c01.jpg scan_box=770,1154,1265,1391 size=700x335
2026-12-03 20:39:17 UTC  CROP  P17 P17_c02.jpg scan_box=1104,1601,1339,1796 size=700x581
2026-12-03 20:39:17 UTC  CROP  P17 P17_c03.jpg scan_box=980,1801,1484,2013 size=700x294 on=G04
2026-12-03 20:39:17 UTC  CROP  P18 P18_c01.jpg scan_box=1277,2011,1575,2124 size=700x265 on=G04
2026-12-03 20:39:17 UTC  CROP  P19 P19_c01.jpg scan_box=1275,2091,1555,2189 size=700x245
2026-12-03 20:39:17 UTC  CROP  P20 P20_c01.jpg scan_box=681,2192,1089,2276 size=700x144
2026-12-03 20:39:17 UTC  CROP  P23 P23_c01.jpg scan_box=390,1864,913,2267 size=700x539 on=G04
2026-12-03 20:39:17 UTC  CROP  P24 P24_c01.jpg scan_box=355,2171,1650,2351 size=700x97 on=G04
2026-12-03 20:39:27 UTC  CROP  P24 P24_c02.jpg scan_box=471,1965,965,2267 size=700x428 on=G04
2026-12-03 20:39:58 UTC  READINGS  places=11 letters=11 seen_sha256=7bd9922e156152e099d7eaa876cb5b4c8c4e71bc38a8c46c524c9aa9d72210cc
2026-12-03 20:40:57 UTC  APPLY  places=11 changed=10 page_sha256=240de1380d4bb5b2e694f1663272a23b29dce0ef72214138f323bb1eed511dcd answers_sha256=8df6c3d079fc2388a082ed9d998cb0e7cdb29ec7e34d474bcbf0eb48662b6697 unknown_commands=0
2026-12-03 20:40:57 UTC  DONE  all conditions hold
2026-12-03 20:45:43 UTC  DONE  all conditions hold
2026-12-03 20:47:31 UTC  DONE  all conditions hold
```
