# How the run worked: Q157x5_42_157-5_212

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_42_157-5_212

Page: cote 157-5, scan 212. Written by tools/done.py from out/progress.log, 2026-12-03 18:21:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:18:29 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=12
2026-12-03 18:19:04 UTC  CROP  P01 P01_c01.jpg scan_box=833,96,978,169 size=700x352
2026-12-03 18:19:04 UTC  CROP  P02 P02_c01.jpg scan_box=779,251,1024,351 size=700x286
2026-12-03 18:19:04 UTC  CROP  P02 P02_c02.jpg scan_box=458,237,571,326 size=700x551
2026-12-03 18:19:05 UTC  CROP  P05 P05_c01.jpg scan_box=846,411,1045,497 size=700x303
2026-12-03 18:19:05 UTC  CROP  P09 P09_c01.jpg scan_box=1344,917,1429,1019 size=583x700
2026-12-03 18:19:05 UTC  CROP  P10 P10_c01.jpg scan_box=277,1129,521,1204 size=700x215
2026-12-03 18:19:05 UTC  CROP  P13 P13_c01.jpg scan_box=677,2220,971,2314 size=700x224
2026-12-03 18:20:18 UTC  CROP  P05 P05_c02.jpg scan_box=952,427,1035,489 size=700x523
2026-12-03 18:20:33 UTC  READINGS  places=6 letters=6 seen_sha256=4b7c21023bdb749db102962ab59a6bf4403c1f6e54571cdcb96fabbde6068a8c
2026-12-03 18:20:58 UTC  CROP  P13 P13_c02.jpg scan_box=905,2222,1050,2292 size=700x338
2026-12-03 18:21:40 UTC  APPLY  places=6 changed=5 page_sha256=a533d3abc4740f9fbb1b0376670ef88e3bf830f2685c78fcc4ef1efaa3bdacdc answers_sha256=73e959325376908adf7538a75043af4782d7d73d7b26327fcf01fa108950e1b5 unknown_commands=0
2026-12-03 18:21:40 UTC  DONE  all conditions hold
```
