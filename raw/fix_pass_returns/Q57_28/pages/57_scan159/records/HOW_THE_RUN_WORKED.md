# How the run worked: Q57_28_57_159

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_28_57_159

Page: cote 57, scan 159. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:05:27 UTC  PLACES  places=2 pictures=8 his=0 placed_by_map=56
2026-12-03 15:07:08 UTC  CROP  P07 P07_c01.jpg scan_box=785,1774,867,1823 size=700x418 on=G08
2026-12-03 15:07:08 UTC  CROP  P57 P57_c01.jpg scan_box=0,1049,330,1444 size=585x700 on=page.jpg
2026-12-03 15:07:09 UTC  CROP  P17 P17_c01.jpg scan_box=1203,1479,1286,1525 size=700x388 on=G06
2026-12-03 15:07:44 UTC  CROP  P57 P57_c02.jpg scan_box=0,1242,129,1327 size=700x461 on=page.jpg
2026-12-03 15:07:58 UTC  READINGS  places=2 letters=3 seen_sha256=460d08a5f9190d429c427a7ea12a60bf84bad4b6e89846f50842810aad48155b
2026-12-03 15:08:40 UTC  CROP  X01 X01_c01.jpg scan_box=874,922,1469,1011 size=700x105 on=G03
2026-12-03 15:09:48 UTC  APPLY  places=2 changed=3 page_sha256=4b188e81872fc2305494f662d3b7a4ed403a98b7c177fffc979c800c177d0a13 answers_sha256=11839e3072b83a1e8b2520346704afa8a446ef8bea050f09725d91b34be9e119 unknown_commands=0
2026-12-03 15:09:48 UTC  DONE  all conditions hold
```
