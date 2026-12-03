# How the run worked: Q157x3_45_157-3_224

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_45_157-3_224

Page: cote 157-3, scan 224. Written by tools/done.py from out/progress.log, 2026-12-03 19:04:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:50:35 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=14
2026-12-03 18:51:30 UTC  CROP  P05 P05_c01.jpg scan_box=221,811,336,919 size=700x657
2026-12-03 18:51:30 UTC  CROP  P09 P09_c01.jpg scan_box=1065,1142,1439,1267 size=700x234
2026-12-03 18:51:30 UTC  CROP  P11 P11_c01.jpg scan_box=976,1315,1501,1448 size=700x177
2026-12-03 18:51:30 UTC  CROP  P11 P11_c02.jpg scan_box=847,1441,1136,1525 size=700x203
2026-12-03 18:51:31 UTC  CROP  P13 P13_c01.jpg scan_box=451,2089,838,2197 size=700x195
2026-12-03 18:52:06 UTC  CROP  P12 P12_c01.jpg scan_box=267,1923,888,2191 size=700x302
2026-12-03 18:52:07 UTC  READINGS  places=5 letters=5 seen_sha256=35321f9f834269602df1a33a90cf0e9b9bd0ecd3d12a8e76da4ed27f46979bb7
2026-12-03 18:53:17 UTC  CROP  P03 P03_c01.jpg scan_box=1414,359,1555,429 size=700x348 on=G02
2026-12-03 18:53:51 UTC  CROP  X01 X01_c01.jpg scan_box=1131,2190,1486,2343 size=700x302 on=G05
2026-12-03 18:54:39 UTC  APPLY  places=5 changed=5 page_sha256=e19741012e07db837c20fe98e2525050fb36f98a52a172240d829d33ddbbdf22 answers_sha256=a3f493d61e3240aae2dafab132692ccc486260750779b50a6f83d5a5249802b0 unknown_commands=0
2026-12-03 18:54:39 UTC  DONE  all conditions hold
2026-12-03 19:04:53 UTC  DONE  all conditions hold
```
