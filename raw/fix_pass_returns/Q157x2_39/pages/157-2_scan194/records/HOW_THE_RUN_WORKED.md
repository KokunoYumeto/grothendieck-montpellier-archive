# How the run worked: Q157x2_39_157-2_194

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_39_157-2_194

Page: cote 157-2, scan 194. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:40:08 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=21
2026-12-03 20:40:20 UTC  CROP  P01 P01_c01.jpg scan_box=267,228,398,350 size=700x652
2026-12-03 20:40:20 UTC  CROP  P02 P02_c01.jpg scan_box=413,210,619,320 size=700x374
2026-12-03 20:40:20 UTC  CROP  P12 P12_c01.jpg scan_box=644,1583,1049,1851 size=700x463
2026-12-03 20:40:20 UTC  CROP  P12 P12_c02.jpg scan_box=989,1572,1214,1693 size=700x376
2026-12-03 20:40:20 UTC  CROP  P15 P15_c01.jpg scan_box=571,2048,767,2168 size=700x429
2026-12-03 20:40:20 UTC  CROP  P17 P17_c01.jpg scan_box=1221,1976,1527,2107 size=700x300
2026-12-03 20:40:21 UTC  CROP  P21 P21_c01.jpg scan_box=1400,2168,1643,2305 size=700x395 on=G03
2026-12-03 20:40:21 UTC  CROP  P20 P20_c01.jpg scan_box=641,2212,907,2307 size=700x250
2026-12-03 20:40:21 UTC  CROP  P04 P04_c01.jpg scan_box=891,396,1118,520 size=700x382
2026-12-03 20:40:37 UTC  READINGS  places=6 letters=6 seen_sha256=3e86cb5befa207aa2f4096c6fa892495e1ab53287a5616510e8fe14217ec9662
2026-12-03 20:40:43 UTC  CROP  X01 X01_c01.jpg scan_box=582,2070,698,2154 size=700x507 on=G03
2026-12-03 20:41:10 UTC  APPLY  places=6 changed=6 page_sha256=efe287bf3669f45b502e9d9f48c6ed71179f964d32510587bc28dab73067889b answers_sha256=7a3a20c08f29977f1029ceb9186053c713a7f7e2db3d877598bfc8235f154529 unknown_commands=0
2026-12-03 20:41:10 UTC  DONE  all conditions hold
2026-12-03 20:47:39 UTC  DONE  all conditions hold
```
