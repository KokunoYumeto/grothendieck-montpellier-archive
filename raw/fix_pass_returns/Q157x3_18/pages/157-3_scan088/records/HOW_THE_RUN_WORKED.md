# How the run worked: Q157x3_18_157-3_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_18_157-3_088

Page: cote 157-3, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:59:37 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=17
2026-12-03 17:00:25 UTC  CROP  P01 P01_c01.jpg scan_box=221,85,884,186 size=700x107
2026-12-03 17:00:25 UTC  CROP  P02 P02_c01.jpg scan_box=1011,390,1080,498 size=447x700
2026-12-03 17:00:26 UTC  CROP  P03 P03_c01.jpg scan_box=520,589,787,700 size=700x291
2026-12-03 17:00:26 UTC  CROP  P04 P04_c01.jpg scan_box=1152,549,1381,635 size=700x263
2026-12-03 17:00:26 UTC  CROP  P08 P08_c01.jpg scan_box=645,1050,912,1167 size=700x307
2026-12-03 17:00:27 UTC  CROP  P08 P08_c02.jpg scan_box=1185,986,1645,1097 size=700x169
2026-12-03 17:00:27 UTC  CROP  P10 P10_c01.jpg scan_box=395,1447,644,1558 size=700x312
2026-12-03 17:00:28 UTC  CROP  P11 P11_c01.jpg scan_box=676,1598,824,1706 size=700x511
2026-12-03 17:00:28 UTC  CROP  P12 P12_c01.jpg scan_box=1448,1546,1648,1629 size=700x290 on=G04
2026-12-03 17:00:29 UTC  CROP  P14 P14_c01.jpg scan_box=599,1817,741,1903 size=700x424
2026-12-03 17:00:29 UTC  CROP  P17 P17_c01.jpg scan_box=1497,2007,1658,2097 size=700x391
2026-12-03 17:00:30 UTC  CROP  X01 X01_c01.jpg scan_box=1186,839,1415,913 size=700x226 on=G02
2026-12-03 17:01:39 UTC  READINGS  places=10 letters=10 seen_sha256=9806b8df7fc7e9b910e69b0beb80cc6b6d4b552365a6ff9c917054a45f600c5c
2026-12-03 17:03:31 UTC  APPLY  places=10 changed=7 page_sha256=f149210950c492827628f42d84e2eb3974112546a256468795710105ae64f0a9 answers_sha256=2fd7669c65bbdec02985fbe0cdd082e27fee24e39cbc918ddc2a0b5a5891de01 unknown_commands=0
2026-12-03 17:03:32 UTC  DONE  all conditions hold
2026-12-03 17:20:16 UTC  DONE  all conditions hold
```
