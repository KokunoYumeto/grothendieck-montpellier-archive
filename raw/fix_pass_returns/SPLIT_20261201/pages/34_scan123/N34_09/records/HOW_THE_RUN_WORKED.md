# How the run worked: N34_09_34_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_09_34_123

Page: cote 34, scan 123. Written by tools/done.py from out/progress.log, 2026-12-01 18:02:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:54:30 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=7
2026-12-01 17:55:17 UTC  CROP  P04 P04_c01.jpg scan_box=943,551,1233,647 size=700x232
2026-12-01 17:55:17 UTC  CROP  P07 P07_c01.jpg scan_box=1064,730,1207,797 size=700x328
2026-12-01 17:55:18 UTC  CROP  P09 P09_c01.jpg scan_box=553,911,729,991 size=700x318
2026-12-01 17:55:18 UTC  CROP  P09 P09_c02.jpg scan_box=915,884,1297,975 size=700x167
2026-12-01 17:55:19 UTC  CROP  P09 P09_c03.jpg scan_box=557,985,1051,1073 size=700x125
2026-12-01 17:55:19 UTC  CROP  P10 P10_c01.jpg scan_box=866,1062,1067,1135 size=700x254
2026-12-01 17:55:19 UTC  CROP  P12 P12_c01.jpg scan_box=807,1249,970,1351 size=700x438
2026-12-01 17:55:20 UTC  CROP  P13 P13_c01.jpg scan_box=597,1343,1089,1453 size=700x157
2026-12-01 17:55:20 UTC  CROP  P19 P19_c01.jpg scan_box=594,1667,1140,1797 size=700x167
2026-12-01 17:56:03 UTC  READINGS  places=7 letters=14 seen_sha256=90ec23f9ce579d8886dd73aacfe6ba1868bc4bbed55199c019a675f6bbc6d8ce
2026-12-01 17:56:37 UTC  CROP  P04 P04_c02.jpg scan_box=758,547,1116,668 size=700x237
2026-12-01 17:56:38 UTC  CROP  P09 P09_c04.jpg scan_box=923,896,1013,973 size=700x599
2026-12-01 17:57:21 UTC  APPLY  places=7 changed=2 page_sha256=dbffb635d5473f5807b94ff166a1bd7644ac6800ae176a6cb1bf51dca351e356 answers_sha256=25b1c35d47fc79cc4a5f89a11a57590ac0d17e3308dbd0e27dbe86f7b99e0c90 unknown_commands=0
2026-12-01 17:57:22 UTC  DONE  all conditions hold
2026-12-01 18:02:31 UTC  DONE  all conditions hold
```
