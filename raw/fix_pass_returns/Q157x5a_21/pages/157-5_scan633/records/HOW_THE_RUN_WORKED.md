# How the run worked: Q157x5a_21_157-5_633

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_21_157-5_633

Page: cote 157-5, scan 633. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:47 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=18
2026-12-03 15:45:48 UTC  CROP  P03 P03_c01.jpg scan_box=520,344,787,435 size=700x239
2026-12-03 15:45:48 UTC  CROP  P03 P03_c02.jpg scan_box=899,340,1242,461 size=700x247
2026-12-03 15:45:48 UTC  CROP  P03 P03_c03.jpg scan_box=1078,433,1414,543 size=700x229
2026-12-03 15:45:48 UTC  CROP  P03 P03_c04.jpg scan_box=1124,572,1577,741 size=700x261
2026-12-03 15:45:49 UTC  CROP  P04 P04_c01.jpg scan_box=379,763,887,930 size=700x230
2026-12-03 15:45:49 UTC  CROP  P06 P06_c01.jpg scan_box=270,1159,500,1239 size=700x243
2026-12-03 15:45:49 UTC  CROP  P10 P10_c01.jpg scan_box=917,1613,1103,1708 size=700x358
2026-12-03 15:45:50 UTC  CROP  P13 P13_c01.jpg scan_box=1464,1699,1657,1806 size=700x388
2026-12-03 15:45:50 UTC  CROP  P15 P15_c01.jpg scan_box=541,1965,645,2054 size=700x599
2026-12-03 15:45:50 UTC  CROP  P17 P17_c01.jpg scan_box=475,2189,607,2294 size=700x557
2026-12-03 15:45:51 UTC  CROP  P18 P18_c01.jpg scan_box=629,2160,885,2282 size=700x334
2026-12-03 15:46:51 UTC  READINGS  places=8 letters=8 seen_sha256=c3ba6475b18c884ec51de52138f971c43876f6048552084923e3e370badefaba
2026-12-03 15:48:25 UTC  APPLY  places=8 changed=8 page_sha256=6743127f206215a582c9f38591447d126649121e56bfc12e3d89b6be40a6ea9b answers_sha256=5afa7034c422245fefd5ff20c8c1ebfec0ba13ebe39b529d77a2d4fbde1cedb3 unknown_commands=0
2026-12-03 15:48:25 UTC  DONE  all conditions hold
```
