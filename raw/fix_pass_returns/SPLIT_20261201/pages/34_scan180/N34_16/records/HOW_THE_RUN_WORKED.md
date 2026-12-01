# How the run worked: N34_16_34_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_16_34_180

Page: cote 34, scan 180. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:52:11 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-01 17:52:36 UTC  CROP  P01 P01_c01.jpg scan_box=684,70,1338,134 size=700x69
2026-12-01 17:52:37 UTC  CROP  P03 P03_c01.jpg scan_box=624,158,774,220 size=700x289
2026-12-01 17:52:37 UTC  CROP  P04 P04_c01.jpg scan_box=874,154,1011,219 size=700x332
2026-12-01 17:52:37 UTC  CROP  P06 P06_c01.jpg scan_box=1364,139,1486,218 size=700x453
2026-12-01 17:52:37 UTC  CROP  P11 P11_c01.jpg scan_box=296,402,422,483 size=700x450
2026-12-01 17:52:37 UTC  CROP  P12 P12_c01.jpg scan_box=591,397,679,463 size=700x525
2026-12-01 17:52:37 UTC  CROP  P14 P14_c01.jpg scan_box=750,480,1118,541 size=700x116
2026-12-01 17:52:38 UTC  CROP  P16 P16_c01.jpg scan_box=996,544,1122,621 size=700x428
2026-12-01 17:52:38 UTC  CROP  P20 P20_c01.jpg scan_box=968,752,1466,854 size=700x143
2026-12-01 17:52:38 UTC  CROP  P23 P23_c01.jpg scan_box=1416,1117,1645,1247 size=700x397
2026-12-01 17:52:38 UTC  CROP  P25 P25_c01.jpg scan_box=302,1359,870,1486 size=700x157
2026-12-01 17:52:38 UTC  CROP  P35 P35_c01.jpg scan_box=1059,1720,1303,1813 size=700x267
2026-12-01 17:52:38 UTC  CROP  P35 P35_c02.jpg scan_box=1269,1700,1535,1809 size=700x287
2026-12-01 17:52:39 UTC  CROP  P38 P38_c01.jpg scan_box=602,2028,787,2122 size=700x356
2026-12-01 17:53:35 UTC  READINGS  places=13 letters=25 seen_sha256=371f70f8dd4a534255d30f888d022144705ceb59750fe63ee93da072e981a77b
2026-12-01 17:54:34 UTC  CROP  P25 P25_c02.jpg scan_box=558,1337,820,1468 size=700x350
2026-12-01 17:55:29 UTC  APPLY  places=13 changed=8 page_sha256=008850f8ed77df298159f38ba7ca22f21355b9fd03a12781921ce857895bb8df answers_sha256=06320be8aecc11115b011efe7c2d91f16787e333b66649420339335f26843f89 unknown_commands=0
2026-12-01 17:55:29 UTC  DONE  all conditions hold
2026-12-01 18:26:20 UTC  DONE  all conditions hold
```
