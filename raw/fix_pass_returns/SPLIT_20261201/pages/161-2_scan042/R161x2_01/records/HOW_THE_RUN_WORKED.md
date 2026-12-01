# How the run worked: R161x2_01_161-2_042

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R161x2_01_161-2_042

Page: cote 161-2, scan 42. Written by tools/done.py from out/progress.log, 2026-12-01 18:15:02 UTC.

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
| a letter | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 9 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:07:38 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-01 18:08:34 UTC  CROP  P04 P04_c01.jpg scan_box=1073,129,1335,190 size=700x163
2026-12-01 18:08:35 UTC  CROP  P05 P05_c01.jpg scan_box=774,166,1084,225 size=700x133
2026-12-01 18:08:35 UTC  CROP  P07 P07_c01.jpg scan_box=171,316,423,392 size=700x211
2026-12-01 18:08:36 UTC  CROP  P08 P08_c01.jpg scan_box=463,275,825,397 size=700x236
2026-12-01 18:08:37 UTC  CROP  P10 P10_c01.jpg scan_box=819,357,1100,453 size=700x239
2026-12-01 18:08:38 UTC  CROP  P11 P11_c01.jpg scan_box=852,498,992,538 size=700x200
2026-12-01 18:08:38 UTC  CROP  P12 P12_c01.jpg scan_box=970,479,1280,544 size=700x147
2026-12-01 18:08:39 UTC  CROP  P17 P17_c01.jpg scan_box=467,791,858,966 size=700x313
2026-12-01 18:08:39 UTC  CROP  P18 P18_c01.jpg scan_box=898,1079,1215,1147 size=700x150
2026-12-01 18:08:39 UTC  CROP  P19 P19_c01.jpg scan_box=781,1265,1326,1354 size=700x114
2026-12-01 18:08:40 UTC  CROP  P20 P20_c01.jpg scan_box=631,1343,1201,1428 size=700x104
2026-12-01 18:08:40 UTC  CROP  P20 P20_c02.jpg scan_box=446,1489,989,1561 size=700x93
2026-12-01 18:09:35 UTC  READINGS  places=11 letters=22 seen_sha256=8809e0a9ee7516c28e898ddae6ebf66a78e8cac070413480177212e0aefb7c06
2026-12-01 18:10:38 UTC  CROP  P04 P04_c02.jpg scan_box=758,151,1044,201 size=700x122
2026-12-01 18:12:41 UTC  APPLY  places=11 changed=4 page_sha256=153bd0964b22decfcff6e0079668b48a1edeadee8cb2742bdac206da749555b9 answers_sha256=b4d438af52ca418a63543bb0c9ec59865fb89985f61c5ce50d5abc20d1da3d6f unknown_commands=0
2026-12-01 18:12:41 UTC  DONE  all conditions hold
2026-12-01 18:15:02 UTC  DONE  all conditions hold
```
