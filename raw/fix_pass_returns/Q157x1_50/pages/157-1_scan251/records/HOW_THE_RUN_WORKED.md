# How the run worked: Q157x1_50_157-1_251

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_50_157-1_251

Page: cote 157-1, scan 251. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:58 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=15
2026-12-03 15:41:02 UTC  CROP  P01 P01_c01.jpg scan_box=239,101,446,158 size=700x193
2026-12-03 15:41:02 UTC  CROP  P02 P02_c01.jpg scan_box=565,172,683,255 size=700x492
2026-12-03 15:41:02 UTC  CROP  P02 P02_c02.jpg scan_box=884,171,1000,261 size=700x543
2026-12-03 15:41:03 UTC  CROP  P03 P03_c01.jpg scan_box=850,528,962,595 size=700x419
2026-12-03 15:41:03 UTC  CROP  P05 P05_c01.jpg scan_box=471,946,569,1024 size=700x557
2026-12-03 15:41:03 UTC  CROP  P07 P07_c01.jpg scan_box=613,1153,696,1217 size=700x540
2026-12-03 15:41:03 UTC  CROP  P08 P08_c01.jpg scan_box=1415,1094,1523,1198 size=700x674
2026-12-03 15:41:04 UTC  CROP  P09 P09_c01.jpg scan_box=1215,1203,1522,1272 size=700x157
2026-12-03 15:41:04 UTC  CROP  P11 P11_c01.jpg scan_box=718,1966,814,2080 size=589x700
2026-12-03 15:41:04 UTC  CROP  P11 P11_c02.jpg scan_box=1237,1945,1414,2035 size=700x356
2026-12-03 15:41:05 UTC  CROP  P12 P12_c01.jpg scan_box=579,2078,784,2183 size=700x359
2026-12-03 15:41:05 UTC  CROP  P13 P13_c01.jpg scan_box=773,2121,873,2208 size=700x609
2026-12-03 15:41:05 UTC  CROP  P14 P14_c01.jpg scan_box=1020,2111,1126,2191 size=700x528
2026-12-03 15:41:06 UTC  CROP  P15 P15_c01.jpg scan_box=740,2232,848,2305 size=700x473
2026-12-03 15:41:06 UTC  CROP  P15 P15_c02.jpg scan_box=1322,2201,1460,2297 size=700x487
2026-12-03 15:42:15 UTC  READINGS  places=12 letters=12 seen_sha256=b25db0fb11136a60de9a14e369115bdbea67e73e5b834c10baf38235a2a6b5b2
2026-12-03 15:43:52 UTC  CROP  P02 P02_c03.jpg scan_box=241,194,304,264 size=630x700
2026-12-03 15:45:26 UTC  APPLY  places=12 changed=9 page_sha256=167b396a965970a88d0eff5b0a439c0b2c94c5a9d4a8a5673acd008ba5ceb329 answers_sha256=dc9aa359f808752d138ea81eb31a69385fc1edb924a4c25b66236f2396aa577b unknown_commands=0
2026-12-03 15:45:26 UTC  DONE  all conditions hold
```
