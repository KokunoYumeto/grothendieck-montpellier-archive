# How the run worked: Q57_16_57_211

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_16_57_211

Page: cote 57, scan 211. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:51:00 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=25
2026-12-03 14:51:58 UTC  CROP  P01 P01_c01.jpg scan_box=252,20,921,117 size=700x101
2026-12-03 14:51:58 UTC  CROP  P01 P01_c02.jpg scan_box=903,19,1643,139 size=700x114
2026-12-03 14:51:58 UTC  CROP  P02 P02_c01.jpg scan_box=997,96,1494,160 size=700x90
2026-12-03 14:51:58 UTC  CROP  P02 P02_c02.jpg scan_box=268,156,640,242 size=700x162
2026-12-03 14:51:58 UTC  CROP  P04 P04_c01.jpg scan_box=287,276,832,357 size=700x104
2026-12-03 14:51:59 UTC  CROP  P07 P07_c01.jpg scan_box=1426,401,1533,480 size=700x517
2026-12-03 14:51:59 UTC  CROP  P09 P09_c01.jpg scan_box=316,692,428,781 size=700x556
2026-12-03 14:51:59 UTC  CROP  P12 P12_c01.jpg scan_box=615,908,748,1000 size=700x484
2026-12-03 14:51:59 UTC  CROP  P13 P13_c01.jpg scan_box=1273,892,1327,939 size=700x609
2026-12-03 14:51:59 UTC  CROP  P15 P15_c01.jpg scan_box=323,1121,945,1205 size=700x95
2026-12-03 14:52:00 UTC  CROP  P16 P16_c01.jpg scan_box=341,1225,614,1300 size=700x192
2026-12-03 14:52:00 UTC  CROP  P17 P17_c01.jpg scan_box=1256,1406,1647,1507 size=700x181
2026-12-03 14:52:00 UTC  CROP  P20 P20_c01.jpg scan_box=1144,1562,1651,1679 size=700x162
2026-12-03 14:52:00 UTC  CROP  P22 P22_c01.jpg scan_box=1489,1664,1616,1741 size=700x424
2026-12-03 14:52:01 UTC  CROP  P24 P24_c01.jpg scan_box=775,1824,1562,1924 size=700x89
2026-12-03 14:52:01 UTC  CROP  P26 P26_c01.jpg scan_box=45,47,227,185 size=700x531 on=G01
2026-12-03 14:53:19 UTC  READINGS  places=14 letters=28 seen_sha256=2bf3d2ef4e8034147b7cd3c53251d9ed071e3531d8fae7826e7ed21af0698781
2026-12-03 14:57:01 UTC  APPLY  places=14 changed=11 page_sha256=ac8bb091217726f1d10033f47df6f945d48ec3cd5c31be1cc36c6bfafbc06f1e answers_sha256=ac5d3e8d981ba34db1fa5021df8e97c749a7b2b13f7efe530b80a7dea090f9d9 unknown_commands=0
2026-12-03 14:57:01 UTC  DONE  all conditions hold
2026-12-03 15:09:09 UTC  DONE  all conditions hold
```
