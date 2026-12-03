# How the run worked: Q157x2_63_157-2_313

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_63_157-2_313

Page: cote 157-2, scan 313. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:51 UTC.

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
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:31 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=13
2026-12-03 15:31:30 UTC  CROP  P01 P01_c01.jpg scan_box=1199,209,1357,304 size=700x421
2026-12-03 15:31:30 UTC  CROP  P02 P02_c01.jpg scan_box=530,309,770,406 size=700x283
2026-12-03 15:31:31 UTC  CROP  P02 P02_c02.jpg scan_box=965,520,1291,617 size=700x208
2026-12-03 15:31:31 UTC  CROP  P03 P03_c01.jpg scan_box=584,695,917,792 size=700x204
2026-12-03 15:31:31 UTC  CROP  P04 P04_c01.jpg scan_box=674,933,855,1012 size=700x306
2026-12-03 15:31:31 UTC  CROP  P05 P05_c01.jpg scan_box=1373,889,1521,1018 size=700x610
2026-12-03 15:31:31 UTC  CROP  P06 P06_c01.jpg scan_box=455,1118,946,1214 size=700x137
2026-12-03 15:31:32 UTC  CROP  P09 P09_c01.jpg scan_box=1351,1484,1662,1647 size=700x367
2026-12-03 15:31:32 UTC  CROP  P11 P11_c01.jpg scan_box=1322,1986,1578,2079 size=700x254
2026-12-03 15:31:32 UTC  CROP  P13 P13_c01.jpg scan_box=976,2126,1123,2228 size=700x486
2026-12-03 15:31:33 UTC  CROP  P13 P13_c02.jpg scan_box=1243,2242,1610,2352 size=700x210
2026-12-03 15:32:21 UTC  CROP  P09 P09_c02.jpg scan_box=571,1539,914,1637 size=700x200
2026-12-03 15:33:13 UTC  READINGS  places=9 letters=9 seen_sha256=dc76f15d35191992dce2dfd3ef5834b6101e9331ec916bfa2cb0428a6af17498
2026-12-03 15:35:43 UTC  APPLY  places=9 changed=8 page_sha256=e07f635f7122d770b3d9f6e53810473f678ea72ac93edb79e210012adc21b1d8 answers_sha256=5823eef521e6c989f768ce7b16f9c2e2e24ddd47a7f7d5396a6cf85186762a29 unknown_commands=0
2026-12-03 15:35:44 UTC  DONE  all conditions hold
2026-12-03 16:01:51 UTC  DONE  all conditions hold
```
