# How the run worked: Q157x5_62_157-5_314

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_62_157-5_314

Page: cote 157-5, scan 314. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:35 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=24
2026-12-03 15:44:15 UTC  CROP  P02 P02_c01.jpg scan_box=1030,50,1148,130 size=700x475
2026-12-03 15:44:15 UTC  CROP  P04 P04_c01.jpg scan_box=449,343,585,447 size=700x535
2026-12-03 15:44:16 UTC  CROP  P04 P04_c02.jpg scan_box=555,406,679,499 size=700x525
2026-12-03 15:44:16 UTC  CROP  P05 P05_c01.jpg scan_box=1073,598,1243,692 size=700x387
2026-12-03 15:44:16 UTC  CROP  P06 P06_c01.jpg scan_box=1020,847,1315,954 size=700x254
2026-12-03 15:44:16 UTC  CROP  P06 P06_c02.jpg scan_box=1302,848,1610,955 size=700x243
2026-12-03 15:44:16 UTC  CROP  P12 P12_c01.jpg scan_box=949,1202,1219,1287 size=700x220
2026-12-03 15:44:17 UTC  CROP  P13 P13_c01.jpg scan_box=490,1313,678,1401 size=700x328
2026-12-03 15:44:17 UTC  CROP  P13 P13_c02.jpg scan_box=227,1337,471,1487 size=700x430
2026-12-03 15:44:17 UTC  CROP  P15 P15_c01.jpg scan_box=738,1786,849,1874 size=700x555
2026-12-03 15:44:17 UTC  CROP  P18 P18_c01.jpg scan_box=255,1981,321,2053 size=642x700
2026-12-03 15:44:18 UTC  CROP  P22 P22_c01.jpg scan_box=1292,1967,1515,2054 size=700x273
2026-12-03 15:44:18 UTC  CROP  X01 X01_c01.jpg scan_box=371,61,566,216 size=700x556 on=G01
2026-12-03 15:44:18 UTC  CROP  X02 X02_c01.jpg scan_box=849,131,1053,245 size=700x391 on=G01
2026-12-03 15:47:57 UTC  READINGS  places=9 letters=9 seen_sha256=901fe1f7e9cfcaf56263465bf3a32839aa62faf5a9a53eafd3a05a8a2252062c
2026-12-03 15:54:03 UTC  APPLY  places=9 changed=9 page_sha256=829734ca7b14d14e9a261d2ebf206239786c0b805534e44cd213d6fd718a4a34 answers_sha256=7d8fcaa233a5c482874699281f9f033a18239bf3f5ce5eed5911fd5dd062cd0e unknown_commands=0
2026-12-03 15:54:03 UTC  DONE  all conditions hold
2026-12-03 15:57:38 UTC  DONE  all conditions hold
```
