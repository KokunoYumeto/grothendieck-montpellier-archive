# How the run worked: R78_02_78_091

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R78_02_78_091

Page: cote 78, scan 91. Written by tools/done.py from out/progress.log, 2026-12-01 18:01:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:53:17 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=6
2026-12-01 17:53:46 UTC  CROP  P03 P03_c01.jpg scan_box=1202,373,1617,461 size=700x148
2026-12-01 17:53:46 UTC  CROP  P15 P15_c01.jpg scan_box=1163,1358,1285,1457 size=700x568
2026-12-01 17:53:47 UTC  CROP  P15 P15_c02.jpg scan_box=1293,1288,1546,1385 size=700x268
2026-12-01 17:53:47 UTC  CROP  P16 P16_c01.jpg scan_box=629,1457,893,1589 size=700x350
2026-12-01 17:53:47 UTC  CROP  P17 P17_c01.jpg scan_box=181,1731,693,1914 size=700x250
2026-12-01 17:53:47 UTC  CROP  P18 P18_c01.jpg scan_box=673,1776,1163,1918 size=700x203
2026-12-01 17:53:47 UTC  CROP  P18 P18_c02.jpg scan_box=662,1908,1210,2032 size=700x158
2026-12-01 17:53:48 UTC  CROP  P19 P19_c01.jpg scan_box=209,2050,621,2227 size=700x301
2026-12-01 17:53:48 UTC  CROP  P19 P19_c02.jpg scan_box=1045,2022,1615,2117 size=700x117
2026-12-01 17:54:15 UTC  READINGS  places=6 letters=12 seen_sha256=dcf843d60a913868a06272943c07588a0fc44572d7f6a917f4e62503266da837
2026-12-01 17:54:55 UTC  APPLY  places=6 changed=2 page_sha256=2aefda78c557d35cd1618f6c2800a3670bd08cb7484056fe7ae0d2be6aafff62 answers_sha256=54e7f03f894bc975897c913a01fca8f67d3762ea2a8df531d964908b22d11b60 unknown_commands=0
2026-12-01 17:54:55 UTC  DONE  all conditions hold
2026-12-01 18:01:35 UTC  DONE  all conditions hold
```
