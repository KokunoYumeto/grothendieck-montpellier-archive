# How the run worked: Q156x8_05_156-8_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_05_156-8_025

Page: cote 156-8, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 11:50:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:46:33 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=28
2026-12-03 11:47:29 UTC  CROP  P01 P01_c01.jpg scan_box=946,48,1043,161 size=601x700
2026-12-03 11:47:29 UTC  CROP  P02 P02_c01.jpg scan_box=1305,89,1540,172 size=700x247
2026-12-03 11:47:29 UTC  CROP  P09 P09_c01.jpg scan_box=645,898,868,982 size=700x264
2026-12-03 11:47:29 UTC  CROP  P11 P11_c01.jpg scan_box=1162,871,1359,950 size=700x281
2026-12-03 11:47:30 UTC  CROP  P12 P12_c01.jpg scan_box=718,960,814,1054 size=700x685
2026-12-03 11:47:30 UTC  CROP  P14 P14_c01.jpg scan_box=1429,1010,1514,1085 size=700x618
2026-12-03 11:47:30 UTC  CROP  P17 P17_c01.jpg scan_box=1165,1177,1413,1237 size=700x169
2026-12-03 11:47:30 UTC  CROP  P21 P21_c01.jpg scan_box=328,1819,1062,1909 size=700x86
2026-12-03 11:47:30 UTC  CROP  P22 P22_c01.jpg scan_box=782,1899,928,1956 size=700x273
2026-12-03 11:47:30 UTC  CROP  P24 P24_c01.jpg scan_box=339,2124,515,2212 size=700x350
2026-12-03 11:47:31 UTC  CROP  P26 P26_c01.jpg scan_box=311,2219,399,2286 size=700x533
2026-12-03 11:47:31 UTC  CROP  P27 P27_c01.jpg scan_box=696,2192,1030,2266 size=700x155
2026-12-03 11:47:31 UTC  CROP  P28 P28_c01.jpg scan_box=573,2269,755,2348 size=700x304
2026-12-03 11:47:31 UTC  CROP  P28 P28_c02.jpg scan_box=959,2236,1139,2348 size=700x436
2026-12-03 11:47:31 UTC  CROP  P28 P28_c03.jpg scan_box=1267,2193,1480,2294 size=700x332
2026-12-03 11:48:18 UTC  READINGS  places=13 letters=25 seen_sha256=def00e46c2803760e2fc2ccfc16d7e00663f377b6b16c850680d0c779b2619cb
2026-12-03 11:50:55 UTC  APPLY  places=13 changed=6 page_sha256=d84202467f42743281153f4401e3e54b8d718ed08964be4219acab86861062a5 answers_sha256=3d3f526cc50761f4f603cae55be536d2763c38dd28f2bb4a698089ff28ab66ca unknown_commands=0
2026-12-03 11:50:55 UTC  DONE  all conditions hold
```
