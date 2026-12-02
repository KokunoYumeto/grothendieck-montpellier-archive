# How the run worked: P79_03_79_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_03_79_135

Page: cote 79, scan 135. Written by tools/done.py from out/progress.log, 2026-12-02 08:17:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:26 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=17
2026-12-02 07:58:48 UTC  CROP  P01 P01_c01.jpg scan_box=1461,75,1537,145 size=700x645
2026-12-02 07:58:48 UTC  CROP  P02 P02_c01.jpg scan_box=634,233,943,354 size=700x274
2026-12-02 07:58:49 UTC  CROP  P02 P02_c02.jpg scan_box=1097,223,1227,320 size=700x522
2026-12-02 07:58:49 UTC  CROP  P02 P02_c03.jpg scan_box=1402,381,1605,464 size=700x286
2026-12-02 07:58:49 UTC  CROP  P03 P03_c01.jpg scan_box=870,725,1408,831 size=700x138
2026-12-02 07:58:50 UTC  CROP  P05 P05_c01.jpg scan_box=507,1193,606,1300 size=648x700
2026-12-02 07:58:50 UTC  CROP  P06 P06_c01.jpg scan_box=1022,1294,1185,1389 size=700x408
2026-12-02 07:58:50 UTC  CROP  P07 P07_c01.jpg scan_box=1225,1215,1606,1365 size=700x276
2026-12-02 07:58:51 UTC  CROP  P08 P08_c01.jpg scan_box=879,1426,999,1524 size=700x572
2026-12-02 07:58:51 UTC  CROP  P08 P08_c02.jpg scan_box=1365,1412,1510,1527 size=700x555
2026-12-02 07:58:51 UTC  CROP  P09 P09_c01.jpg scan_box=305,1596,577,1700 size=700x268
2026-12-02 07:58:52 UTC  CROP  P12 P12_c01.jpg scan_box=689,1665,1148,1761 size=700x146
2026-12-02 07:58:52 UTC  CROP  P13 P13_c01.jpg scan_box=663,1832,873,1913 size=700x270
2026-12-02 07:58:52 UTC  CROP  P14 P14_c01.jpg scan_box=883,1822,1643,1936 size=700x105
2026-12-02 07:58:53 UTC  CROP  P15 P15_c01.jpg scan_box=573,1928,657,2029 size=582x700
2026-12-02 07:58:53 UTC  CROP  P16 P16_c01.jpg scan_box=838,1926,985,1985 size=700x281
2026-12-02 07:58:54 UTC  CROP  P18 P18_c01.jpg scan_box=44,1272,321,1517 size=700x619
2026-12-02 07:59:44 UTC  CROP  P14 P14_c02.jpg scan_box=559,1869,824,1969 size=700x264
2026-12-02 07:59:45 UTC  CROP  P02 P02_c04.jpg scan_box=1328,245,1505,315 size=700x277
2026-12-02 08:00:13 UTC  READINGS  places=15 letters=30 seen_sha256=b5e6cb8df45f5c52d12c16afac875dd21da7ca3b784d5eeb62d28d8c309a3d07
2026-12-02 08:01:39 UTC  APPLY  places=15 changed=1 page_sha256=acb92dc61defcce71116a454b0e84b30a1539eca2d8c1bee5b4bba7d2564a3ca answers_sha256=8e9b7b9056fc35aac310c9102b0d52ceb6877b5e649d337439fd7d0b673957ff unknown_commands=0
2026-12-02 08:01:39 UTC  DONE  all conditions hold
2026-12-02 08:17:23 UTC  DONE  all conditions hold
```
