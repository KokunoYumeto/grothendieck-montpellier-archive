# How the run worked: Q157x2_54_157-2_268

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_54_157-2_268

Page: cote 157-2, scan 268. Written by tools/done.py from out/progress.log, 2026-12-03 15:40:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:29 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=26
2026-12-03 15:35:13 UTC  CROP  P01 P01_c01.jpg scan_box=935,104,1011,182 size=682x700
2026-12-03 15:35:15 UTC  CROP  P05 P05_c01.jpg scan_box=866,350,1389,447 size=700x130
2026-12-03 15:35:15 UTC  CROP  P06 P06_c01.jpg scan_box=1502,524,1599,615 size=700x657
2026-12-03 15:35:16 UTC  CROP  P07 P07_c01.jpg scan_box=1400,606,1589,698 size=700x341
2026-12-03 15:35:17 UTC  CROP  P08 P08_c01.jpg scan_box=276,700,649,795 size=700x178
2026-12-03 15:35:17 UTC  CROP  P15 P15_c01.jpg scan_box=779,1233,892,1331 size=700x607
2026-12-03 15:35:18 UTC  CROP  P23 P23_c01.jpg scan_box=1449,1761,1594,1818 size=700x275
2026-12-03 15:35:18 UTC  CROP  P24 P24_c01.jpg scan_box=770,1840,1174,1969 size=700x224
2026-12-03 15:36:49 UTC  READINGS  places=8 letters=8 seen_sha256=1976b6c6ed4336b7dc540cf891e907f46a1cc2037bd2ec57e20386636c80e948
2026-12-03 15:38:42 UTC  CROP  P07 P07_c02.jpg scan_box=1272,605,1398,686 size=700x450
2026-12-03 15:38:43 UTC  CROP  P24 P24_c02.jpg scan_box=1001,2021,1112,2096 size=700x473
2026-12-03 15:40:37 UTC  APPLY  places=8 changed=2 page_sha256=4f1dfe085710939f963c5efd3fcef0416f869935187962489cae076c2cedcccb answers_sha256=4fba34b3cf4628227581e9ff731c1c74af2e4389547f986be256458835161676 unknown_commands=0
2026-12-03 15:40:37 UTC  DONE  all conditions hold
```
