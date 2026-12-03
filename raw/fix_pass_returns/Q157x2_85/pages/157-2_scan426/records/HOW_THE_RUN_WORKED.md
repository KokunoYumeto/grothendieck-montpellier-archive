# How the run worked: Q157x2_85_157-2_426

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_85_157-2_426

Page: cote 157-2, scan 426. Written by tools/done.py from out/progress.log, 2026-12-03 18:35:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:24:47 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=15
2026-12-03 18:25:29 UTC  CROP  P01 P01_c01.jpg scan_box=866,39,946,98 size=700x516
2026-12-03 18:25:29 UTC  CROP  P02 P02_c01.jpg scan_box=941,86,1347,165 size=700x136
2026-12-03 18:25:30 UTC  CROP  P04 P04_c01.jpg scan_box=553,412,734,489 size=700x298
2026-12-03 18:25:30 UTC  CROP  P04 P04_c02.jpg scan_box=793,408,1006,491 size=700x273
2026-12-03 18:25:30 UTC  CROP  P12 P12_c01.jpg scan_box=603,1586,757,1690 size=700x473
2026-12-03 18:25:30 UTC  CROP  P12 P12_c02.jpg scan_box=694,1674,868,1785 size=700x447
2026-12-03 18:25:30 UTC  CROP  P12 P12_c03.jpg scan_box=632,1479,807,1582 size=700x412
2026-12-03 18:25:30 UTC  CROP  P14 P14_c01.jpg scan_box=679,2074,793,2130 size=700x344
2026-12-03 18:25:31 UTC  CROP  P15 P15_c01.jpg scan_box=629,2127,952,2323 size=700x425
2026-12-03 18:25:31 UTC  CROP  P15 P15_c02.jpg scan_box=1260,2093,1600,2168 size=700x154
2026-12-03 18:26:36 UTC  READINGS  places=6 letters=6 seen_sha256=68285e485733e9ac9a7fa24e6aaa0aa1fd053418c7423492e6eb11451bdca82d
2026-12-03 18:27:50 UTC  CROP-REFUSED  P15 used=10 cap=10
2026-12-03 18:27:50 UTC  CROP  X01 X01_c01.jpg scan_box=548,991,630,1042 size=700x435 on=G04
2026-12-03 18:28:31 UTC  APPLY-STOPPED  row P01: the choice is open, so the reading is a doubt mark \unsure{a|b} with the readings the ink allows, the favoured first; it is '\deleted{\illegible{1}}'.
2026-12-03 18:28:48 UTC  APPLY  places=6 changed=5 page_sha256=74aa269b4d62eefd02af560ca6aabfdbf707f2e9a13f6f953bcaca30921d086f answers_sha256=1ce62af21d713bd97c547ceb4fa0d29dc44246e93f84ad4acc893d5b9fa52e3c unknown_commands=0
2026-12-03 18:28:49 UTC  DONE  all conditions hold
2026-12-03 18:35:45 UTC  DONE  all conditions hold
```
