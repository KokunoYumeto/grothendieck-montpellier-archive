# How the run worked: Q157x4_29_157-4_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_29_157-4_144

Page: cote 157-4, scan 144. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:14 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=17
2026-12-03 15:17:32 UTC  CROP  P01 P01_c01.jpg scan_box=881,82,1004,157 size=700x427
2026-12-03 15:17:33 UTC  CROP  P02 P02_c01.jpg scan_box=467,158,615,259 size=700x478
2026-12-03 15:17:33 UTC  CROP  P02 P02_c02.jpg scan_box=1116,158,1544,282 size=700x203
2026-12-03 15:17:33 UTC  CROP  P03 P03_c01.jpg scan_box=1050,268,1325,339 size=700x181
2026-12-03 15:17:33 UTC  CROP  P05 P05_c01.jpg scan_box=823,425,1222,503 size=700x137
2026-12-03 15:17:33 UTC  CROP  P08 P08_c01.jpg scan_box=557,740,749,790 size=700x182
2026-12-03 15:17:34 UTC  CROP  P09 P09_c01.jpg scan_box=608,780,1013,998 size=700x377
2026-12-03 15:17:34 UTC  CROP  P13 P13_c01.jpg scan_box=232,1360,398,1428 size=700x287
2026-12-03 15:17:34 UTC  CROP  P17 P17_c01.jpg scan_box=486,1851,1333,2008 size=700x130
2026-12-03 15:19:22 UTC  READINGS  places=8 letters=8 seen_sha256=9f9171e575322d94d07fd6fbb2673923e6fd0cd7b4158ccfa3388b010a4f32c8
2026-12-03 15:22:12 UTC  APPLY  places=8 changed=5 page_sha256=040cfcc88c65d3048bfbe5a1fa083e21508b854369f3c87b2ab356d103435d6f answers_sha256=c8da89e91128c76d8e3ec0aa17395f485fc470907f3daaadb1ba4226965476f9 unknown_commands=0
2026-12-03 15:22:12 UTC  DONE  all conditions hold
```
