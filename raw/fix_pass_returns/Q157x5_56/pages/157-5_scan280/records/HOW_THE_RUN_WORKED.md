# How the run worked: Q157x5_56_157-5_280

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_56_157-5_280

Page: cote 157-5, scan 280. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:43 UTC.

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
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:37 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=16
2026-12-03 15:27:06 UTC  CROP  P03 P03_c01.jpg scan_box=606,497,868,625 size=700x342
2026-12-03 15:27:06 UTC  CROP  P07 P07_c01.jpg scan_box=492,1216,606,1297 size=700x497
2026-12-03 15:27:06 UTC  CROP  P08 P08_c01.jpg scan_box=640,1218,779,1321 size=700x519
2026-12-03 15:27:06 UTC  CROP  P10 P10_c01.jpg scan_box=361,1371,896,1480 size=700x143
2026-12-03 15:27:07 UTC  CROP  P11 P11_c01.jpg scan_box=1388,1307,1651,1394 size=700x232
2026-12-03 15:27:07 UTC  CROP  P13 P13_c01.jpg scan_box=1083,1760,1308,1869 size=700x339
2026-12-03 15:27:07 UTC  CROP  P13 P13_c02.jpg scan_box=1301,1733,1665,1864 size=700x252
2026-12-03 15:27:07 UTC  CROP  P14 P14_c01.jpg scan_box=510,1944,788,2119 size=700x441
2026-12-03 15:27:08 UTC  CROP  P14 P14_c02.jpg scan_box=857,1944,1049,2060 size=700x423
2026-12-03 15:27:08 UTC  CROP  P15 P15_c01.jpg scan_box=947,2053,1044,2121 size=700x491
2026-12-03 15:27:08 UTC  CROP  P16 P16_c01.jpg scan_box=528,2181,898,2272 size=700x172
2026-12-03 15:27:09 UTC  CROP  P16 P16_c02.jpg scan_box=898,2181,1050,2245 size=700x295
2026-12-03 15:29:00 UTC  READINGS  places=9 letters=9 seen_sha256=3c90f1915dc72f8aa2e2c71a5145e5a5944203ab76e988e5a3439711a448ccde
2026-12-03 15:31:42 UTC  APPLY  places=9 changed=7 page_sha256=b698900f3c3d9c7e7fe3ba75c8d17cbe694c459a6b66f6a496b0f009f2001f9b answers_sha256=bb60c8f1a78f62f77899b2727d3f06d4d248b337238889ed0c407f8dabf54125 unknown_commands=0
2026-12-03 15:31:43 UTC  DONE  all conditions hold
```
