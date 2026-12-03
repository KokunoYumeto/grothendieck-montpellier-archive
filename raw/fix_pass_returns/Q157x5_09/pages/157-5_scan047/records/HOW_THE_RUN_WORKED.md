# How the run worked: Q157x5_09_157-5_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_09_157-5_047

Page: cote 157-5, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 16:45:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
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
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:25:27 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=11
2026-12-03 16:27:35 UTC  CROP  P01 P01_c01.jpg scan_box=413,196,591,263 size=700x263
2026-12-03 16:27:35 UTC  CROP  P01 P01_c02.jpg scan_box=918,134,1185,196 size=700x163
2026-12-03 16:27:36 UTC  CROP  P02 P02_c01.jpg scan_box=1220,431,1496,535 size=700x264
2026-12-03 16:27:36 UTC  CROP  P02 P02_c02.jpg scan_box=1164,631,1422,765 size=700x364
2026-12-03 16:27:36 UTC  CROP  P03 P03_c01.jpg scan_box=378,1124,868,1211 size=700x124
2026-12-03 16:27:36 UTC  CROP  P04 P04_c01.jpg scan_box=1461,1176,1561,1258 size=700x574
2026-12-03 16:27:36 UTC  CROP  P05 P05_c01.jpg scan_box=1016,1298,1277,1387 size=700x239
2026-12-03 16:27:36 UTC  CROP  P06 P06_c01.jpg scan_box=468,1497,562,1577 size=700x596
2026-12-03 16:27:37 UTC  CROP  P08 P08_c01.jpg scan_box=628,1639,887,1739 size=700x270
2026-12-03 16:27:37 UTC  CROP  P09 P09_c01.jpg scan_box=511,2006,807,2145 size=700x329
2026-12-03 16:27:37 UTC  CROP  P10 P10_c01.jpg scan_box=1333,2150,1585,2213 size=700x175 on=G05
2026-12-03 16:27:37 UTC  CROP  P11 P11_c01.jpg scan_box=338,2290,605,2344 size=700x142
2026-12-03 16:30:04 UTC  READINGS  places=10 letters=10 seen_sha256=93aefe36b0411b61bfbff4d75cd13065fe259d110ee736bc8e6e8084ce4da520
2026-12-03 16:34:56 UTC  APPLY  places=10 changed=9 page_sha256=2d4d317ca7f90f140eae652d7d8b1c86cb21cb3ac7ab3a424832873449efb90f answers_sha256=2dfda29241db9f79ccde7f6b35c7a7ad41b3940a81d87dcfd2238f4bfe15951f unknown_commands=0
2026-12-03 16:34:56 UTC  DONE  all conditions hold
2026-12-03 16:45:37 UTC  DONE  all conditions hold
```
