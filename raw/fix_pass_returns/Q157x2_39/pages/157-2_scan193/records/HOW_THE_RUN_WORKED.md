# How the run worked: Q157x2_39_157-2_193

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_39_157-2_193

Page: cote 157-2, scan 193. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:38:59 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=25
2026-12-03 20:39:13 UTC  CROP  P01 P01_c01.jpg scan_box=216,97,556,182 size=700x175
2026-12-03 20:39:14 UTC  CROP  P03 P03_c01.jpg scan_box=355,423,497,531 size=700x532
2026-12-03 20:39:14 UTC  CROP  P03 P03_c02.jpg scan_box=495,418,716,531 size=700x358
2026-12-03 20:39:14 UTC  CROP  P04 P04_c01.jpg scan_box=842,407,994,501 size=700x433
2026-12-03 20:39:14 UTC  CROP  P17 P17_c01.jpg scan_box=926,1476,1226,1586 size=700x257
2026-12-03 20:39:14 UTC  CROP  P17 P17_c02.jpg scan_box=1209,1444,1444,1553 size=700x325
2026-12-03 20:39:14 UTC  CROP  P19 P19_c01.jpg scan_box=1438,1510,1564,1651 size=626x700
2026-12-03 20:39:28 UTC  READINGS  places=5 letters=5 seen_sha256=72bf6721a80ca042aa185dfe56b17ab3a7c709b2f30d1e8acdfad500136583eb
2026-12-03 20:40:07 UTC  APPLY  places=5 changed=4 page_sha256=7c9473625612a94c8f591abc5fc34a0f405bcdf211b0d03492cab3efd7066705 answers_sha256=7b1c23f215d061cdbade12269f04ea9e3b6b79f832b13edcc2588c3dd9863e1a unknown_commands=0
2026-12-03 20:40:07 UTC  DONE  all conditions hold
2026-12-03 20:47:39 UTC  DONE  all conditions hold
```
