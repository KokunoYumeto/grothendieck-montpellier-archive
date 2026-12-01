# How the run worked: R83_08_83_114

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R83_08_83_114

Page: cote 83, scan 114. Written by tools/done.py from out/progress.log, 2026-12-01 18:12:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:46:53 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=5
2026-12-01 17:47:27 UTC  CROP  P02 P02_c01.jpg scan_box=795,39,1030,192 size=700x456
2026-12-01 17:47:27 UTC  CROP  P09 P09_c01.jpg scan_box=329,1036,1146,1419 size=700x328
2026-12-01 17:47:27 UTC  CROP  P09 P09_c02.jpg scan_box=901,1175,1591,1612 size=700x443
2026-12-01 17:47:28 UTC  CROP  P10 P10_c01.jpg scan_box=423,1779,1164,1908 size=700x122
2026-12-01 17:47:28 UTC  CROP  P15 P15_c01.jpg scan_box=1350,2168,1658,2261 size=700x211
2026-12-01 17:47:28 UTC  CROP  P18 P18_c01.jpg scan_box=1172,2285,1661,2354 size=700x99
2026-12-01 17:47:29 UTC  CROP  P19 P19_c01.jpg scan_box=52,2088,665,2312 size=700x256
2026-12-01 17:48:20 UTC  READINGS  places=6 letters=12 seen_sha256=f709fbd20763f89cf611b8110511f1a49f576356ca35b2f8b1ade5ad8107ec0d
2026-12-01 17:48:45 UTC  CROP  P19 P19_c02.jpg scan_box=225,2091,664,2339 size=700x395 on=G04
2026-12-01 17:50:06 UTC  APPLY  places=6 changed=1 page_sha256=21eb4484a7986687faccaf4756415566f909ffd7e576817d5e42869b75cd1727 answers_sha256=9396ebea37289c8455a07d5638975d0a11b40dc3c7b6c537002b7e2d50407859 unknown_commands=0
2026-12-01 17:50:06 UTC  DONE  all conditions hold
2026-12-01 18:12:19 UTC  DONE  all conditions hold
```
