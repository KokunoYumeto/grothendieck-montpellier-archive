# How the run worked: Q157x5_68_157-5_342

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_68_157-5_342

Page: cote 157-5, scan 342. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:54 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=19
2026-12-03 15:40:42 UTC  CROP  P01 P01_c01.jpg scan_box=232,230,350,365 size=612x700
2026-12-03 15:40:42 UTC  CROP  P02 P02_c01.jpg scan_box=498,256,691,362 size=700x384
2026-12-03 15:40:43 UTC  CROP  P03 P03_c01.jpg scan_box=1273,320,1513,454 size=700x391
2026-12-03 15:40:43 UTC  CROP  P04 P04_c01.jpg scan_box=777,468,950,567 size=700x401
2026-12-03 15:40:43 UTC  CROP  P05 P05_c01.jpg scan_box=868,584,1165,671 size=700x205
2026-12-03 15:40:43 UTC  CROP  P06 P06_c01.jpg scan_box=261,764,540,849 size=700x213 on=G02
2026-12-03 15:40:44 UTC  CROP  P08 P08_c01.jpg scan_box=280,860,737,974 size=700x175 on=G02
2026-12-03 15:40:44 UTC  CROP  P09 P09_c01.jpg scan_box=264,1008,553,1131 size=700x298
2026-12-03 15:40:44 UTC  CROP  P14 P14_c01.jpg scan_box=869,1723,1131,1877 size=700x411
2026-12-03 15:40:44 UTC  CROP  P15 P15_c01.jpg scan_box=900,1879,1036,1965 size=700x443
2026-12-03 15:40:45 UTC  CROP  P17 P17_c01.jpg scan_box=579,2153,755,2270 size=700x465
2026-12-03 15:40:45 UTC  CROP  P18 P18_c01.jpg scan_box=1337,2062,1566,2180 size=700x361
2026-12-03 15:40:45 UTC  CROP  P19 P19_c01.jpg scan_box=1235,2183,1450,2300 size=700x381
2026-12-03 15:40:46 UTC  CROP  P16 P16_c01.jpg scan_box=288,2167,401,2320 size=517x700
2026-12-03 15:42:19 UTC  READINGS  places=13 letters=13 seen_sha256=ab508febe804e59cee87bb5fe8409c70adf45a6afb2fd179fd7e1b2392a02457
2026-12-03 15:43:23 UTC  CROP  P04 P04_c02.jpg scan_box=505,465,699,593 size=700x462
2026-12-03 15:43:23 UTC  CROP  P19 P19_c02.jpg scan_box=1413,2198,1523,2277 size=700x503
2026-12-03 15:45:16 UTC  APPLY  places=13 changed=13 page_sha256=3d1512309d5133237a4f3d73dfe58198c96e7628aac42466e86bcddaf3f5549e answers_sha256=415082ad68a296427e4c9d3fef5fce3ddb7c60f49c44caf9c9c7b555b89bc542 unknown_commands=0
2026-12-03 15:45:16 UTC  DONE  all conditions hold
2026-12-03 15:57:53 UTC  DONE  all conditions hold
```
