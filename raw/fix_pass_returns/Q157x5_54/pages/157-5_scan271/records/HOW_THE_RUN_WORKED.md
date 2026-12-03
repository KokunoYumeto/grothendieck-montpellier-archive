# How the run worked: Q157x5_54_157-5_271

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_54_157-5_271

Page: cote 157-5, scan 271. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:13:27 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=27
2026-12-03 20:13:37 UTC  CROP  P01 P01_c01.jpg scan_box=579,15,863,124 size=700x269 on=page.jpg
2026-12-03 20:13:37 UTC  CROP  P02 P02_c01.jpg scan_box=622,84,755,217 size=700x700
2026-12-03 20:13:37 UTC  CROP  P04 P04_c01.jpg scan_box=713,180,976,274 size=700x250
2026-12-03 20:13:37 UTC  CROP  P08 P08_c01.jpg scan_box=732,549,1198,681 size=700x198
2026-12-03 20:13:38 UTC  CROP  P09 P09_c01.jpg scan_box=787,805,935,933 size=700x605
2026-12-03 20:13:38 UTC  CROP  P10 P10_c01.jpg scan_box=238,1016,560,1161 size=700x315
2026-12-03 20:13:38 UTC  CROP  P11 P11_c01.jpg scan_box=1267,910,1397,1036 size=700x678
2026-12-03 20:13:38 UTC  CROP  P13 P13_c01.jpg scan_box=203,1121,392,1273 size=700x563
2026-12-03 20:13:38 UTC  CROP  P14 P14_c01.jpg scan_box=601,1221,918,1353 size=700x291
2026-12-03 20:13:38 UTC  CROP  P17 P17_c01.jpg scan_box=261,1358,672,1497 size=700x237
2026-12-03 20:13:38 UTC  CROP  P19 P19_c01.jpg scan_box=983,1340,1195,1484 size=700x475
2026-12-03 20:13:38 UTC  CROP  P21 P21_c01.jpg scan_box=281,1678,438,1833 size=700x691
2026-12-03 20:13:38 UTC  CROP  P22 P22_c01.jpg scan_box=521,1626,1024,1845 size=700x305
2026-12-03 20:13:38 UTC  CROP  P22 P22_c02.jpg scan_box=1011,1616,1662,1774 size=700x170
2026-12-03 20:13:38 UTC  CROP  P24 P24_c01.jpg scan_box=264,1903,452,2058 size=700x577
2026-12-03 20:13:38 UTC  CROP  P03 P03_c01.jpg scan_box=1267,15,1683,184 size=700x284 on=page.jpg
2026-12-03 20:15:02 UTC  CROP-REFUSED  P11 used=16 cap=16
2026-12-03 20:15:13 UTC  READINGS  places=14 letters=14 seen_sha256=af9a9b9d9492a126733f29d711c1a5b6934795eac711559b0dac14444daad2e7
2026-12-03 20:15:46 UTC  APPLY  places=14 changed=7 page_sha256=e9f25a7312158091ca1568fcd78384bfefe9b25851d2a273bce097c83fcd7e82 answers_sha256=f951ecc51f3c3c44edb102f0a05c83e6f7f4e62f9fdf71aceb34ab24f8f435c2 unknown_commands=0
2026-12-03 20:15:46 UTC  DONE  all conditions hold
2026-12-03 20:18:39 UTC  DONE  all conditions hold
```
