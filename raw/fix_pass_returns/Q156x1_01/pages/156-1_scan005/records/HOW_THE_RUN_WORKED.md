# How the run worked: Q156x1_01_156-1_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_01_156-1_005

Page: cote 156-1, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 19:30:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:15:05 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=5
2026-12-03 19:16:15 UTC  CROP  P01 P01_c01.jpg scan_box=1266,162,1355,237 size=700x590
2026-12-03 19:16:15 UTC  CROP  P03 P03_c01.jpg scan_box=938,369,1052,443 size=700x454
2026-12-03 19:16:15 UTC  CROP  P04 P04_c01.jpg scan_box=985,592,1496,699 size=700x147
2026-12-03 19:16:15 UTC  CROP  P04 P04_c02.jpg scan_box=261,823,957,927 size=700x105
2026-12-03 19:16:16 UTC  CROP  P05 P05_c01.jpg scan_box=874,1863,1542,2002 size=700x146
2026-12-03 19:16:16 UTC  CROP  P05 P05_c02.jpg scan_box=1072,2061,1559,2278 size=700x312
2026-12-03 19:16:16 UTC  CROP  P06 P06_c01.jpg scan_box=1275,961,1671,1249 size=700x509
2026-12-03 19:16:16 UTC  CROP  P07 P07_c01.jpg scan_box=1259,1963,1671,2331 size=700x625
2026-12-03 19:16:16 UTC  CROP  P08 P08_c01.jpg scan_box=0,718,356,1205 size=512x700 on=page.jpg
2026-12-03 19:16:16 UTC  CROP  P09 P09_c01.jpg scan_box=13,1150,290,1473 size=600x700
2026-12-03 19:16:17 UTC  CROP  P11 P11_c01.jpg scan_box=43,2007,496,2199 size=700x297 on=page.jpg
2026-12-03 19:16:17 UTC  CROP  P12 P12_c01.jpg scan_box=1231,2063,1675,2347 size=700x448 on=page.jpg
2026-12-03 19:16:42 UTC  CROP  P05 P05_c03.jpg scan_box=1126,1506,1653,1673 size=700x222
2026-12-03 19:17:22 UTC  READINGS  places=10 letters=19 seen_sha256=646c9199134126a409c6e77d064629633b5334399f8d8a43b195f8a99e0e7200
2026-12-03 19:19:38 UTC  APPLY  places=10 changed=8 page_sha256=3fb58d6ab4dd52cb548b347661d93555152d110b31ff428935ad06263bbf71fe answers_sha256=efe7b478b632f4532aa22ab9ef856dfc27b4441e05439281778165a5231f3bfc unknown_commands=0
2026-12-03 19:19:38 UTC  DONE  all conditions hold
2026-12-03 19:30:11 UTC  DONE  all conditions hold
```
