# How the run worked: R78_04_78_120

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R78_04_78_120

Page: cote 78, scan 120. Written by tools/done.py from out/progress.log, 2026-12-01 18:03:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 2 |

| decided by | places |
|---|---|
| PAGE | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:53:12 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-01 17:53:28 UTC  CROP  P10 P10_c01.jpg scan_box=515,1055,633,1118 size=700x374
2026-12-01 17:53:29 UTC  CROP  P11 P11_c01.jpg scan_box=306,1152,607,1269 size=700x272
2026-12-01 17:53:40 UTC  CROP  P10 P10_c02.jpg scan_box=298,933,427,1002 size=700x374
2026-12-01 17:53:41 UTC  CROP  P10 P10_c03.jpg scan_box=1111,1246,1176,1312 size=689x700
2026-12-01 17:53:48 UTC  READINGS  places=2 letters=4 seen_sha256=160c1522308da523ab9aaa96d5b99754157f98dd5e309ad2b2e388ce83c49163
2026-12-01 17:54:01 UTC  APPLY  places=2 changed=0 page_sha256=06555929639c37327be6c6620beea63dcb28c5091ed4c3b66928d0de9299c4ec answers_sha256=5962b4d02a31f42e1faedd472b62b0d960ef0d129dd0a4c684e3231d33219e35 unknown_commands=0
2026-12-01 17:54:01 UTC  DONE  all conditions hold
2026-12-01 18:03:01 UTC  DONE  all conditions hold
2026-12-01 18:03:55 UTC  DONE  all conditions hold
```
