# How the run worked: Q157x4_20_157-4_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_20_157-4_097

Page: cote 157-4, scan 97. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:42 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=18
2026-12-03 15:44:36 UTC  CROP  P01 P01_c01.jpg scan_box=171,0,737,450 size=700x557 on=page.jpg
2026-12-03 15:44:37 UTC  CROP  P02 P02_c01.jpg scan_box=236,126,633,220 size=700x166
2026-12-03 15:44:39 UTC  CROP  P15 P15_c01.jpg scan_box=251,1676,849,1869 size=700x226
2026-12-03 15:44:40 UTC  CROP  P19 P19_c01.jpg scan_box=11,346,458,889 size=576x700 on=page.jpg
2026-12-03 15:44:41 UTC  CROP  P20 P20_c01.jpg scan_box=851,953,1561,1119 size=700x164 on=G02
2026-12-03 15:44:43 UTC  CROP  P21 P21_c01.jpg scan_box=1217,1969,1671,2337 size=700x567 on=G04
2026-12-03 15:46:04 UTC  READINGS  places=6 letters=6 seen_sha256=23ec124650f9ce1fc15de5653095c262f5ad14ec831fd06939cd335c69d439db
2026-12-03 15:46:33 UTC  CROP  P20 P20_c02.jpg scan_box=2,618,326,1018 size=567x700 on=G02
2026-12-03 15:46:34 UTC  CROP  P21 P21_c02.jpg scan_box=627,949,1653,1118 size=700x115 on=G03
2026-12-03 15:48:12 UTC  CROP  X01 X01_c01.jpg scan_box=810,2177,1105,2273 size=700x228 on=G04
2026-12-03 15:49:47 UTC  APPLY  places=6 changed=4 page_sha256=4bda78bf6daeb4bacc74d23a94fe91450e1acf338ca5ec4b87c57487358bdc68 answers_sha256=ec888b7890e81f11aa83b98a3dc1b3d61dea27b69c122b6e09e5cc345ca3c82a unknown_commands=0
2026-12-03 15:49:48 UTC  DONE  all conditions hold
```
