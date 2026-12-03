# How the run worked: Q157x3_42_157-3_210

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_42_157-3_210

Page: cote 157-3, scan 210. Written by tools/done.py from out/progress.log, 2026-12-03 17:25:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:16:11 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=17
2026-12-03 17:17:10 UTC  CROP  P01 P01_c01.jpg scan_box=1130,114,1220,189 size=700x583
2026-12-03 17:17:11 UTC  CROP  P05 P05_c01.jpg scan_box=760,733,1000,816 size=700x242
2026-12-03 17:17:11 UTC  CROP  P07 P07_c01.jpg scan_box=569,1266,978,1370 size=700x178
2026-12-03 17:17:11 UTC  CROP  P11 P11_c01.jpg scan_box=625,1834,955,2022 size=700x399
2026-12-03 17:17:11 UTC  CROP  P11 P11_c02.jpg scan_box=546,2014,948,2213 size=700x347
2026-12-03 17:17:11 UTC  CROP  P12 P12_c01.jpg scan_box=964,2178,1253,2268 size=700x218
2026-12-03 17:17:12 UTC  CROP  P13 P13_c01.jpg scan_box=1360,2160,1656,2240 size=700x189
2026-12-03 17:17:12 UTC  CROP  P14 P14_c01.jpg scan_box=527,2251,918,2329 size=700x140
2026-12-03 17:17:12 UTC  CROP  P16 P16_c01.jpg scan_box=1418,2224,1556,2306 size=700x416
2026-12-03 17:17:12 UTC  CROP  P18 P18_c01.jpg scan_box=21,471,385,942 size=541x700 on=G02
2026-12-03 17:17:24 UTC  CROP  P07 P07_c02.jpg scan_box=239,1258,331,1330 size=700x548
2026-12-03 17:17:24 UTC  CROP  P18 P18_c02.jpg scan_box=158,587,303,712 size=700x603 on=G02
2026-12-03 17:18:23 UTC  READINGS  places=9 letters=9 seen_sha256=4b0a2fd8bfe6c437defedb88e26ecd586049e1d42ed212ac6d29caa85b348382
2026-12-03 17:21:07 UTC  APPLY  places=9 changed=8 page_sha256=dccd091185ea4f95dc351e7811e53429de9b7bf39cd480c713802ec7883f1b3f answers_sha256=defe43a002877e6f75458dd6c2d9bf688e7f6d574ebd6ce3086e36c5da7b2df1 unknown_commands=0
2026-12-03 17:21:07 UTC  DONE  all conditions hold
2026-12-03 17:25:27 UTC  DONE  all conditions hold
```
