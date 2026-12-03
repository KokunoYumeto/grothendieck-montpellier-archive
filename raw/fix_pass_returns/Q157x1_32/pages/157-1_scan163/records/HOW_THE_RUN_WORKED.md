# How the run worked: Q157x1_32_157-1_163

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_32_157-1_163

Page: cote 157-1, scan 163. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:26 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=19
2026-12-03 15:43:14 UTC  CROP  P01 P01_c01.jpg scan_box=639,67,1039,148 size=700x142
2026-12-03 15:43:14 UTC  CROP  P02 P02_c01.jpg scan_box=1087,210,1296,295 size=700x285
2026-12-03 15:43:14 UTC  CROP  P05 P05_c01.jpg scan_box=357,475,596,575 size=700x293
2026-12-03 15:43:15 UTC  CROP  P07 P07_c01.jpg scan_box=1470,445,1662,539 size=700x343
2026-12-03 15:43:15 UTC  CROP  P07 P07_c02.jpg scan_box=490,545,764,622 size=700x197
2026-12-03 15:43:15 UTC  CROP  P12 P12_c01.jpg scan_box=427,1049,845,1313 size=700x442
2026-12-03 15:43:16 UTC  CROP  P14 P14_c01.jpg scan_box=241,1349,514,1483 size=700x344
2026-12-03 15:43:16 UTC  CROP  P15 P15_c01.jpg scan_box=1282,1493,1587,1579 size=700x197
2026-12-03 15:43:16 UTC  CROP  P18 P18_c01.jpg scan_box=331,2231,556,2328 size=700x302
2026-12-03 15:43:56 UTC  READINGS  places=8 letters=8 seen_sha256=6e45649066366a699086c54536ddc1a0f04251efc4ec46f11395467fd279c515
2026-12-03 15:45:01 UTC  CROP  X01 X01_c01.jpg scan_box=447,1813,571,1887 size=700x418 on=G04
2026-12-03 15:45:17 UTC  CROP  X02 X02_c01.jpg scan_box=821,553,1109,609 size=700x136 on=G01
2026-12-03 15:46:12 UTC  APPLY  places=8 changed=9 page_sha256=be6c544ae1868b905c8065dc7b1dd5deeeefde2042f08d61671f15eb30ac8c92 answers_sha256=4f44c0a8a546567f9faf0367755e8b413cf259714026dac210f9f2159f84e108 unknown_commands=0
2026-12-03 15:46:12 UTC  DONE  all conditions hold
2026-12-03 15:57:43 UTC  DONE  all conditions hold
```
