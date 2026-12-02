# How the run worked: Q93_31_93_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_31_93_120

Page: cote 93, scan 120. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:55:18 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=26
2026-12-02 08:56:12 UTC  CROP  P01 P01_c01.jpg scan_box=311,51,559,127 size=700x215
2026-12-02 08:56:12 UTC  CROP  P03 P03_c01.jpg scan_box=524,174,924,247 size=700x128
2026-12-02 08:56:12 UTC  CROP  P03 P03_c02.jpg scan_box=1050,170,1394,311 size=700x287
2026-12-02 08:56:12 UTC  CROP  P04 P04_c01.jpg scan_box=775,380,849,436 size=700x530
2026-12-02 08:56:12 UTC  CROP  P05 P05_c01.jpg scan_box=894,287,1092,485 size=700x700
2026-12-02 08:56:12 UTC  CROP  P06 P06_c01.jpg scan_box=224,680,445,809 size=700x409 on=page.jpg
2026-12-02 08:56:12 UTC  CROP  P08 P08_c01.jpg scan_box=542,889,1051,958 size=700x95
2026-12-02 08:56:13 UTC  CROP  P10 P10_c01.jpg scan_box=781,1052,1086,1140 size=700x202
2026-12-02 08:56:13 UTC  CROP  P14 P14_c01.jpg scan_box=995,1391,1180,1449 size=700x219
2026-12-02 08:56:13 UTC  CROP  P15 P15_c01.jpg scan_box=512,1453,891,1527 size=700x137
2026-12-02 08:56:13 UTC  CROP  P16 P16_c01.jpg scan_box=419,1547,545,1605 size=700x322
2026-12-02 08:56:13 UTC  CROP  P18 P18_c01.jpg scan_box=758,1627,854,1706 size=700x576
2026-12-02 08:56:13 UTC  CROP  P23 P23_c01.jpg scan_box=655,1971,825,2056 size=700x350
2026-12-02 08:56:14 UTC  CROP  P23 P23_c02.jpg scan_box=839,1957,1226,2043 size=700x156
2026-12-02 08:56:14 UTC  CROP  P24 P24_c01.jpg scan_box=1138,2056,1235,2121 size=700x469
2026-12-02 08:56:14 UTC  CROP  P26 P26_c01.jpg scan_box=1079,2134,1213,2202 size=700x355
2026-12-02 08:56:14 UTC  CROP  P27 P27_c01.jpg scan_box=1219,2142,1458,2207 size=700x190
2026-12-02 09:03:46 UTC  READINGS  places=15 letters=30 seen_sha256=bcfa379dc4d84fb46e49ae8569a8bba7f8239fe46edbe5251e88193492c79cc7
2026-12-02 09:05:14 UTC  CROP  X01 X01_c01.jpg scan_box=289,1809,378,1891 size=700x645 on=G05
2026-12-02 09:05:14 UTC  CROP  P24 P24_c02.jpg scan_box=1058,708,1186,782 size=700x405 on=G03
2026-12-02 09:06:24 UTC  APPLY  places=15 changed=12 page_sha256=9b48ae60056f6db60542d5c9ca956372f27e587bf7f57f5b46465f3f15ca8a9d answers_sha256=7913eb211f16cadabc81bb13914a44b558543a9c96ea02e2b65bbc9a915e694a unknown_commands=0
2026-12-02 09:06:25 UTC  DONE  all conditions hold
2026-12-02 09:33:31 UTC  DONE  all conditions hold
```
