# How the run worked: Q29_25_29_168

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_25_29_168

Page: cote 29, scan 168. Written by tools/done.py from out/progress.log, 2026-12-03 12:35:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:32:58 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=10
2026-12-03 12:33:24 UTC  CROP  P01 P01_c01.jpg scan_box=909,83,1233,179 size=700x207
2026-12-03 12:33:24 UTC  CROP  P01 P01_c02.jpg scan_box=286,627,635,748 size=700x243
2026-12-03 12:33:25 UTC  CROP  P01 P01_c03.jpg scan_box=941,520,1387,741 size=700x347
2026-12-03 12:33:25 UTC  CROP  P02 P02_c01.jpg scan_box=394,1215,1080,1315 size=700x102
2026-12-03 12:33:25 UTC  CROP  P04 P04_c01.jpg scan_box=1290,1299,1406,1397 size=700x591
2026-12-03 12:33:25 UTC  CROP  P05 P05_c01.jpg scan_box=378,1425,639,1512 size=700x233
2026-12-03 12:33:25 UTC  CROP  P06 P06_c01.jpg scan_box=361,1623,602,1712 size=700x259
2026-12-03 12:33:25 UTC  CROP  P07 P07_c01.jpg scan_box=373,1739,563,1820 size=700x298
2026-12-03 12:33:25 UTC  CROP  P08 P08_c01.jpg scan_box=740,1898,944,1966 size=700x233
2026-12-03 12:33:26 UTC  CROP  P09 P09_c01.jpg scan_box=1054,1846,1496,1938 size=700x146
2026-12-03 12:33:26 UTC  CROP  P10 P10_c01.jpg scan_box=1172,1898,1421,1965 size=700x188
2026-12-03 12:33:26 UTC  CROP  P11 P11_c01.jpg scan_box=133,829,426,1187 size=573x700 on=page.jpg
2026-12-03 12:34:06 UTC  READINGS  places=11 letters=22 seen_sha256=6c6ce83ee49ed6e02f88458b7406e99470066d3ff6dc373d733cc9642d1c0557
2026-12-03 12:34:38 UTC  CROP  P01 P01_c04.jpg scan_box=1192,847,1638,1099 size=700x396
2026-12-03 12:35:46 UTC  APPLY  places=11 changed=3 page_sha256=b87823244b71f562abffdd9b897945368f27afec38c2580bdbd39651ef37a6e2 answers_sha256=eb4319c617191c4e8c97ed05b4bbc9d2d7b51685cbd3162f4dc88d819566f67f unknown_commands=0
2026-12-03 12:35:46 UTC  DONE  all conditions hold
```
