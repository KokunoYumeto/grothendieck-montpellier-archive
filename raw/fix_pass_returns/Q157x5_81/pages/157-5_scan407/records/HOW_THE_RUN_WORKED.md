# How the run worked: Q157x5_81_157-5_407

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_81_157-5_407

Page: cote 157-5, scan 407. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:07 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=16
2026-12-03 15:38:01 UTC  CROP  P01 P01_c01.jpg scan_box=639,19,751,110 size=700x569
2026-12-03 15:38:02 UTC  CROP  P02 P02_c01.jpg scan_box=445,110,781,178 size=700x142
2026-12-03 15:38:02 UTC  CROP  P04 P04_c01.jpg scan_box=772,487,853,557 size=700x605
2026-12-03 15:38:02 UTC  CROP  P05 P05_c01.jpg scan_box=780,577,1057,697 size=700x303
2026-12-03 15:38:02 UTC  CROP  P05 P05_c02.jpg scan_box=1282,563,1641,681 size=700x230
2026-12-03 15:38:03 UTC  CROP  P06 P06_c01.jpg scan_box=285,686,507,831 size=700x457
2026-12-03 15:38:03 UTC  CROP  P07 P07_c01.jpg scan_box=1003,686,1253,780 size=700x263
2026-12-03 15:38:03 UTC  CROP  P08 P08_c01.jpg scan_box=578,794,772,902 size=700x390
2026-12-03 15:38:03 UTC  CROP  P09 P09_c01.jpg scan_box=841,784,1084,893 size=700x314
2026-12-03 15:38:04 UTC  CROP  P12 P12_c01.jpg scan_box=443,1545,563,1622 size=700x449
2026-12-03 15:38:04 UTC  CROP  P13 P13_c01.jpg scan_box=323,1649,500,1763 size=700x451
2026-12-03 15:38:04 UTC  CROP  P14 P14_c01.jpg scan_box=1154,1560,1331,1661 size=700x399
2026-12-03 15:38:05 UTC  CROP  P15 P15_c01.jpg scan_box=1299,1792,1432,1882 size=700x474
2026-12-03 15:39:13 UTC  READINGS  places=12 letters=12 seen_sha256=38cfee6f13a74f3ff795c89d3760e330ab3fcf2e420b8ff724c333ccf9dd540c
2026-12-03 15:39:42 UTC  CROP  P13 P13_c02.jpg scan_box=1282,380,1368,458 size=700x635 on=G02
2026-12-03 15:39:42 UTC  CROP  P13 P13_c03.jpg scan_box=848,1208,945,1320 size=606x700 on=G03
2026-12-03 15:41:00 UTC  APPLY  places=12 changed=10 page_sha256=329998a13fce6a58e150c0b370085d37cb76e67369a8b1e05c7161e320cb81aa answers_sha256=24badcc00b567eccec00014b776015074bbad811813f9dcd1091376833c0e06d unknown_commands=0
2026-12-03 15:41:00 UTC  DONE  all conditions hold
2026-12-03 15:55:01 UTC  DONE  all conditions hold
```
