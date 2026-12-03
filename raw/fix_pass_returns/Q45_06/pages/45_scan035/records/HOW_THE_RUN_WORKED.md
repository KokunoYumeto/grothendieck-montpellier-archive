# How the run worked: Q45_06_45_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_06_45_035

Page: cote 45, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:00 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=19
2026-12-03 15:42:57 UTC  CROP  P04 P04_c01.jpg scan_box=711,159,991,247 size=700x220
2026-12-03 15:42:57 UTC  CROP  P05 P05_c01.jpg scan_box=374,272,718,369 size=700x197
2026-12-03 15:42:58 UTC  CROP  P05 P05_c02.jpg scan_box=1466,275,1771,386 size=700x255
2026-12-03 15:42:58 UTC  CROP  P11 P11_c01.jpg scan_box=1145,1574,1564,1674 size=700x167
2026-12-03 15:42:58 UTC  CROP  P12 P12_c01.jpg scan_box=726,1817,1032,1888 size=700x162
2026-12-03 15:42:58 UTC  CROP  P13 P13_c01.jpg scan_box=916,1872,1120,1936 size=700x220
2026-12-03 15:42:59 UTC  CROP  P14 P14_c01.jpg scan_box=897,1940,1524,2040 size=700x112
2026-12-03 15:42:59 UTC  CROP  P18 P18_c01.jpg scan_box=1102,2171,1243,2223 size=700x258
2026-12-03 15:42:59 UTC  CROP  P19 P19_c01.jpg scan_box=1499,2164,1709,2223 size=700x197
2026-12-03 15:42:59 UTC  CROP  X01 X01_c01.jpg scan_box=681,777,914,850 size=700x219 on=G02
2026-12-03 15:44:10 UTC  CROP  P14 P14_c02.jpg scan_box=1221,1931,1521,2012 size=700x189
2026-12-03 15:44:35 UTC  READINGS  places=8 letters=16 seen_sha256=b12b79ff609e39dccaf1d3f0a1ce2243e2866293919c65ca5113251c27067aa5
2026-12-03 15:46:15 UTC  APPLY  places=8 changed=4 page_sha256=239a48a896a701ccc0225438f578ec72a94de02183f22b0702ee32f1d02029a9 answers_sha256=865850036b547aa5ebb7f046d3e325b8a063f31940de82381e7106308fc0d372 unknown_commands=0
2026-12-03 15:46:15 UTC  DONE  all conditions hold
```
