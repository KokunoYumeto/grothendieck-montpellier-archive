# How the run worked: Q157x3_23_157-3_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_23_157-3_115

Page: cote 157-3, scan 115. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:00 UTC.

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
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:07:41 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=19
2026-12-03 17:08:33 UTC  CROP  P04 P04_c01.jpg scan_box=654,306,772,389 size=700x492
2026-12-03 17:08:33 UTC  CROP  P05 P05_c01.jpg scan_box=1244,307,1354,394 size=700x554
2026-12-03 17:08:34 UTC  CROP  P07 P07_c01.jpg scan_box=1075,366,1654,487 size=700x146
2026-12-03 17:08:34 UTC  CROP  P09 P09_c01.jpg scan_box=707,684,855,751 size=700x317
2026-12-03 17:08:34 UTC  CROP  P10 P10_c01.jpg scan_box=1434,645,1568,725 size=700x418
2026-12-03 17:08:34 UTC  CROP  P11 P11_c01.jpg scan_box=255,814,517,885 size=700x190
2026-12-03 17:08:35 UTC  CROP  P16 P16_c01.jpg scan_box=1085,1068,1196,1166 size=700x618
2026-12-03 17:08:35 UTC  CROP  P16 P16_c02.jpg scan_box=607,1108,701,1250 size=463x700
2026-12-03 17:08:35 UTC  CROP  X01 X01_c01.jpg scan_box=724,1951,805,2000 size=700x423 on=G04
2026-12-03 17:09:51 UTC  READINGS  places=7 letters=7 seen_sha256=2128c505b1ab975262e57f3fdeb801da30fa180f1c9961733aef8b7942252f74
2026-12-03 17:11:28 UTC  APPLY  places=7 changed=6 page_sha256=8d2c61b0a6d032835395dd61fa169609f81ac3927e6aa0d8d03eb95042c4f5e5 answers_sha256=db6d9f0ec8f88a2dccee2249b4749798e9937c1ac2e71f5d9f6a91beba9f55bd unknown_commands=0
2026-12-03 17:11:28 UTC  DONE  all conditions hold
2026-12-03 17:18:00 UTC  DONE  all conditions hold
```
