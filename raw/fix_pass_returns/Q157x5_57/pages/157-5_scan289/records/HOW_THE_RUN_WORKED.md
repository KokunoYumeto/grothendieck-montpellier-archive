# How the run worked: Q157x5_57_157-5_289

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_57_157-5_289

Page: cote 157-5, scan 289. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:24 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=23
2026-12-03 15:57:18 UTC  CROP  P01 P01_c01.jpg scan_box=652,85,825,174 size=700x360
2026-12-03 15:57:19 UTC  CROP  P02 P02_c01.jpg scan_box=984,39,1297,162 size=700x275
2026-12-03 15:57:19 UTC  CROP  P04 P04_c01.jpg scan_box=1339,163,1539,240 size=700x270
2026-12-03 15:57:19 UTC  CROP  P06 P06_c01.jpg scan_box=552,430,644,512 size=700x624
2026-12-03 15:57:19 UTC  CROP  P10 P10_c01.jpg scan_box=803,1129,895,1205 size=700x578
2026-12-03 15:57:19 UTC  CROP  P11 P11_c01.jpg scan_box=574,1263,669,1358 size=700x700
2026-12-03 15:57:20 UTC  CROP  P12 P12_c01.jpg scan_box=1090,1197,1209,1301 size=700x612
2026-12-03 15:57:20 UTC  CROP  P16 P16_c01.jpg scan_box=1537,1382,1638,1475 size=700x645
2026-12-03 15:57:20 UTC  CROP  P17 P17_c01.jpg scan_box=646,2051,764,2133 size=700x486
2026-12-03 15:58:28 UTC  READINGS  places=9 letters=9 seen_sha256=06041f1d9fae68b6143047d2af2faa10779d874b8e8abbeb5e788779d80190c7
2026-12-03 15:59:18 UTC  CROP  P17 P17_c02.jpg scan_box=598,527,729,605 size=700x417 on=G02
2026-12-03 15:59:19 UTC  CROP  X01 X01_c01.jpg scan_box=990,2253,1090,2328 size=700x525 on=G04
2026-12-03 16:00:42 UTC  APPLY  places=9 changed=7 page_sha256=7e8601c66be235bbe27505b9ee8918bfa3d78426854269d853d4207e14050142 answers_sha256=243ed0ca8c2e71c2ccc31d19fdba9bff0becff6ad442a145799e8d49df1308f2 unknown_commands=0
2026-12-03 16:00:42 UTC  DONE  all conditions hold
2026-12-03 16:02:19 UTC  DONE  all conditions hold
```
