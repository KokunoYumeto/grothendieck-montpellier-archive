# How the run worked: Q157x1_15_157-1_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_15_157-1_076

Page: cote 157-1, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 16:46:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:39:59 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=19
2026-12-03 16:41:09 UTC  CROP  P01 P01_c01.jpg scan_box=617,247,757,352 size=700x525
2026-12-03 16:41:09 UTC  CROP  P03 P03_c01.jpg scan_box=1460,565,1665,674 size=700x372
2026-12-03 16:41:09 UTC  CROP  P06 P06_c01.jpg scan_box=1261,814,1440,904 size=700x352
2026-12-03 16:41:09 UTC  CROP  P10 P10_c01.jpg scan_box=1287,1072,1554,1163 size=700x239
2026-12-03 16:41:09 UTC  CROP  P11 P11_c01.jpg scan_box=375,1536,469,1613 size=700x573
2026-12-03 16:41:09 UTC  CROP  P15 P15_c01.jpg scan_box=531,1774,783,1865 size=700x253 on=G05
2026-12-03 16:41:10 UTC  CROP  P18 P18_c01.jpg scan_box=512,2154,725,2244 size=700x296
2026-12-03 16:41:10 UTC  CROP  P12 P12_c01.jpg scan_box=892,1475,990,1555 size=700x571 on=G04
2026-12-03 16:42:10 UTC  CROP  P06 P06_c02.jpg scan_box=1335,819,1433,900 size=700x579
2026-12-03 16:42:48 UTC  READINGS  places=7 letters=7 seen_sha256=4a2d96a404b5c7c4d61da3a0397df2038ad14ce57c53676d80b682e90e8a729f
2026-12-03 16:45:40 UTC  APPLY  places=7 changed=6 page_sha256=2ecfcfb269ac2ac2b9e0907bad370126926ba4fa575d10964dcf9666ee23ea6c answers_sha256=3a8b448d34ecdae31b049999f526b282feeff1a882a4bee0bc85f7e11fdd6014 unknown_commands=0
2026-12-03 16:45:40 UTC  DONE  all conditions hold
2026-12-03 16:46:00 UTC  DONE  all conditions hold
```
