# How the run worked: Q157x1_39_157-1_200

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_39_157-1_200

Page: cote 157-1, scan 200. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:22 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=23
2026-12-03 15:57:39 UTC  CROP  P01 P01_c01.jpg scan_box=694,15,810,101 size=700x519
2026-12-03 15:57:39 UTC  CROP  P07 P07_c01.jpg scan_box=462,527,668,661 size=700x455 on=G01
2026-12-03 15:57:39 UTC  CROP  P08 P08_c01.jpg scan_box=374,745,668,840 size=700x226
2026-12-03 15:57:39 UTC  CROP  P09 P09_c01.jpg scan_box=720,709,962,824 size=700x333
2026-12-03 15:57:40 UTC  CROP  P12 P12_c01.jpg scan_box=206,1025,294,1117 size=670x700
2026-12-03 15:57:40 UTC  CROP  P14 P14_c01.jpg scan_box=533,1174,1004,1274 size=700x149
2026-12-03 15:57:40 UTC  CROP  P15 P15_c01.jpg scan_box=1491,1226,1610,1309 size=700x488
2026-12-03 15:57:40 UTC  CROP  P16 P16_c01.jpg scan_box=792,1578,921,1657 size=700x429 on=G04
2026-12-03 15:57:41 UTC  CROP  P18 P18_c01.jpg scan_box=1293,1828,1412,1931 size=700x606
2026-12-03 15:57:41 UTC  CROP  P20 P20_c01.jpg scan_box=1018,1956,1245,2073 size=700x361
2026-12-03 15:57:41 UTC  CROP  P22 P22_c01.jpg scan_box=301,2201,795,2312 size=700x157
2026-12-03 15:57:41 UTC  CROP  P23 P23_c01.jpg scan_box=324,2284,555,2346 size=700x188
2026-12-03 15:58:58 UTC  READINGS  places=12 letters=12 seen_sha256=c78aedf1f75911a9eee208635ae1b11e3389ac596c3545d09c1af8aae8bacbab
2026-12-03 16:00:25 UTC  CROP  P23 P23_c02.jpg scan_box=491,2300,564,2345 size=700x432
2026-12-03 16:00:25 UTC  CROP  X01 X01_c01.jpg scan_box=679,640,1040,749 size=700x211 on=G02
2026-12-03 16:04:21 UTC  APPLY  places=12 changed=11 page_sha256=ae1defb33dfd1130f77df47e3e3aebab207d6b6026d6728225da01947ddf6532 answers_sha256=631fd4d7ef493a0f55577e92d5db18abb56b6f0621fbd0d55f88bc1c0dda9855 unknown_commands=0
2026-12-03 16:04:21 UTC  DONE  all conditions hold
2026-12-03 16:05:07 UTC  DONE  all conditions hold
```
