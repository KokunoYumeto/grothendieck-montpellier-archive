# How the run worked: Q157x5_52_157-5_262

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_52_157-5_262

Page: cote 157-5, scan 262. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:45 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=21
2026-12-03 15:54:32 UTC  CROP  P01 P01_c01.jpg scan_box=654,20,750,91 size=700x518
2026-12-03 15:54:33 UTC  CROP  P02 P02_c01.jpg scan_box=707,160,852,277 size=700x565
2026-12-03 15:54:33 UTC  CROP  P02 P02_c02.jpg scan_box=844,192,1017,256 size=700x259
2026-12-03 15:54:33 UTC  CROP  P04 P04_c01.jpg scan_box=1027,378,1180,475 size=700x444
2026-12-03 15:54:33 UTC  CROP  P06 P06_c01.jpg scan_box=1201,534,1339,646 size=700x568
2026-12-03 15:54:33 UTC  CROP  P08 P08_c01.jpg scan_box=960,892,1132,984 size=700x374
2026-12-03 15:54:34 UTC  CROP  P08 P08_c02.jpg scan_box=1151,878,1332,1000 size=700x472
2026-12-03 15:54:34 UTC  CROP  P10 P10_c01.jpg scan_box=156,1126,706,1220 size=700x120
2026-12-03 15:54:34 UTC  CROP  P11 P11_c01.jpg scan_box=474,1162,644,1243 size=700x334
2026-12-03 15:54:34 UTC  CROP  P13 P13_c01.jpg scan_box=605,1632,761,1710 size=700x350
2026-12-03 15:54:35 UTC  CROP  P16 P16_c01.jpg scan_box=278,1832,368,1905 size=700x568
2026-12-03 15:54:35 UTC  CROP  P20 P20_c01.jpg scan_box=743,2149,857,2223 size=700x454
2026-12-03 15:54:35 UTC  CROP  P21 P21_c01.jpg scan_box=601,2213,757,2304 size=700x408
2026-12-03 15:55:43 UTC  READINGS  places=11 letters=11 seen_sha256=968514db7963b9b215ca3aee7b2a7e2e67dced479130d225017e329ffb7873ae
2026-12-03 15:57:36 UTC  APPLY  places=11 changed=10 page_sha256=020e85137ac6e13165284fe45501ee0009977e0d45a0863cd9cd02c5dc5d12da answers_sha256=3958e794d75764d1eb0555d775e1a3f74e253fe17cdaa49849d2db831c272458 unknown_commands=0
2026-12-03 15:57:36 UTC  DONE  all conditions hold
```
