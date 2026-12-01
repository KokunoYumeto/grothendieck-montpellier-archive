# How the run worked: WT34A_34_115

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run WT34A_34_115

Page: cote 34, scan 115. Written by tools/done.py from out/progress.log, 2026-12-01 14:38:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:17:47 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-01 14:17:59 UTC  CROP  P02 P02_c01.jpg scan_box=956,579,1172,651 size=700x233
2026-12-01 14:17:59 UTC  CROP  P03 P03_c01.jpg scan_box=1281,670,1354,725 size=700x527
2026-12-01 14:18:05 UTC  READINGS  places=2 letters=3 seen_sha256=8ac397267845a46652d0830708f3cf043cd84724f945ef2431d9fc0ade515cd0
2026-12-01 14:18:14 UTC  CROP  P02 P02_c02.jpg scan_box=522,580,671,664 size=700x395 on=G01
2026-12-01 14:18:14 UTC  CROP  P02 P02_c03.jpg scan_box=491,776,571,835 size=700x516 on=G01
2026-12-01 14:18:26 UTC  APPLY  places=2 changed=0 page_sha256=ee136aa246cb2b67d01f446fb421d9cdccd9be5f7cc87424c395410163667b9c answers_sha256=c6f26e97dfc6ac7e262c1aacc6800e2005f54042d637e1847873b783338fe934 unknown_commands=0
2026-12-01 14:18:26 UTC  DONE  all conditions hold
2026-12-01 14:36:28 UTC  DONE  all conditions hold
2026-12-01 14:38:40 UTC  READINGS  places=2 letters=3 seen_sha256=5a96ffc28c536be9ed0cdccee31ddbc6dcef617339985d32d1f1adf506ea6e90
2026-12-01 14:38:40 UTC  APPLY  places=2 changed=0 page_sha256=ee136aa246cb2b67d01f446fb421d9cdccd9be5f7cc87424c395410163667b9c answers_sha256=c6f26e97dfc6ac7e262c1aacc6800e2005f54042d637e1847873b783338fe934 unknown_commands=0
2026-12-01 14:38:40 UTC  DONE  all conditions hold
2026-12-01 14:38:42 UTC  DONE  all conditions hold
```
