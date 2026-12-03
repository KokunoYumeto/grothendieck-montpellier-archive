# How the run worked: Q157x1_52_157-1_262

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_52_157-1_262

Page: cote 157-1, scan 262. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:59 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=14
2026-12-03 15:48:56 UTC  CROP  P01 P01_c01.jpg scan_box=876,66,1064,134 size=700x253
2026-12-03 15:48:56 UTC  CROP  P03 P03_c01.jpg scan_box=904,292,1045,350 size=700x288
2026-12-03 15:48:56 UTC  CROP  P04 P04_c01.jpg scan_box=456,424,538,477 size=700x452
2026-12-03 15:48:57 UTC  CROP  P09 P09_c01.jpg scan_box=788,1781,1409,1876 size=700x107
2026-12-03 15:48:57 UTC  CROP  P10 P10_c01.jpg scan_box=597,1901,846,1975 size=700x208
2026-12-03 15:48:57 UTC  CROP  P11 P11_c01.jpg scan_box=560,1988,1000,2071 size=700x132
2026-12-03 15:48:57 UTC  CROP  P12 P12_c01.jpg scan_box=1163,1986,1574,2072 size=700x146
2026-12-03 15:48:58 UTC  CROP  P13 P13_c01.jpg scan_box=595,2105,653,2156 size=700x616
2026-12-03 15:49:47 UTC  CROP  P03 P03_c02.jpg scan_box=786,278,1053,390 size=700x294
2026-12-03 15:50:12 UTC  READINGS  places=8 letters=8 seen_sha256=ceb19a8b4d52339cc605bc63ce2a63a5cd07a2d82a9b64a30e0847b9ad50130c
2026-12-03 15:51:31 UTC  CROP  P07 P07_c01.jpg scan_box=1119,818,1423,922 size=700x239 on=G03
2026-12-03 15:52:32 UTC  APPLY  places=8 changed=7 page_sha256=02ec713b19dc1c95b615f1e3fef95714554bca6637936305b2f4d32b24826a2e answers_sha256=59cedd15ee16c9b4527dbb1dd2f5dae1bd01c624d3034a814012b589f2430d4b unknown_commands=0
2026-12-03 15:52:33 UTC  DONE  all conditions hold
```
