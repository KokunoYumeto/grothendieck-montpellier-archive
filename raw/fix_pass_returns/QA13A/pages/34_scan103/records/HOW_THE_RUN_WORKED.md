# How the run worked: QA13A_34_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA13A_34_103

Page: cote 34, scan 103. Written by tools/done.py from out/progress.log, 2026-12-01 12:50:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 12:16:41 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=23
2026-12-01 12:17:05 UTC  CROP  P01 P01_c01.jpg scan_box=1366,133,1459,197 size=700x482
2026-12-01 12:17:05 UTC  CROP  P02 P02_c01.jpg scan_box=1016,210,1106,277 size=700x521
2026-12-01 12:17:05 UTC  CROP  P03 P03_c01.jpg scan_box=1187,209,1350,271 size=700x266
2026-12-01 12:17:05 UTC  CROP  P04 P04_c01.jpg scan_box=1116,345,1276,420 size=700x328
2026-12-01 12:17:05 UTC  CROP  P05 P05_c01.jpg scan_box=226,422,519,478 size=700x134
2026-12-01 12:17:05 UTC  CROP  P06 P06_c01.jpg scan_box=994,416,1255,473 size=700x153
2026-12-01 12:17:05 UTC  CROP  P07 P07_c01.jpg scan_box=1385,463,1486,539 size=700x527
2026-12-01 12:17:05 UTC  CROP  P12 P12_c01.jpg scan_box=922,951,1231,1049 size=700x222
2026-12-01 12:17:05 UTC  CROP  P15 P15_c01.jpg scan_box=363,1245,712,1306 size=700x122
2026-12-01 12:17:06 UTC  CROP  P18 P18_c01.jpg scan_box=1483,1296,1588,1357 size=700x407
2026-12-01 12:17:06 UTC  CROP  P19 P19_c01.jpg scan_box=1108,1536,1267,1597 size=700x269
2026-12-01 12:17:06 UTC  CROP  P20 P20_c01.jpg scan_box=611,1634,851,1726 size=700x268
2026-12-01 12:17:06 UTC  CROP  P20 P20_c02.jpg scan_box=895,1610,1191,1766 size=700x369
2026-12-01 12:17:06 UTC  CROP  P21 P21_c01.jpg scan_box=618,1834,840,1931 size=700x306
2026-12-01 12:17:06 UTC  CROP  P21 P21_c02.jpg scan_box=850,1814,1125,1931 size=700x298
2026-12-01 12:17:06 UTC  CROP  P23 P23_c01.jpg scan_box=724,1952,1010,2052 size=700x245
2026-12-01 12:17:06 UTC  CROP  P23 P23_c02.jpg scan_box=1019,1955,1340,2049 size=700x205
2026-12-01 12:17:06 UTC  CROP  P24 P24_c01.jpg scan_box=935,0,1122,76 size=700x284 on=page.jpg
2026-12-01 12:19:58 UTC  REFUSED  readings.py: out/seen.tsv has no full row (what the ink shows, and your reading) for: P14. Write those rows, then run this again.
2026-12-01 12:20:04 UTC  READINGS  places=24 letters=44 seen_sha256=03845062963cfc080d8f7c1533d984994491b2e92e4db2c4283ef6afe6545eda
2026-12-01 12:20:19 UTC  CROP  P11 P11_c01.jpg scan_box=658,780,698,823 size=651x700
2026-12-01 12:20:19 UTC  CROP  P14 P14_c01.jpg scan_box=1492,1166,1659,1211 size=700x189
2026-12-01 12:20:19 UTC  CROP  P15 P15_c02.jpg scan_box=250,1297,349,1356 size=700x417
2026-12-01 12:20:20 UTC  CROP  P20 P20_c03.jpg scan_box=838,1628,934,1721 size=700x678
2026-12-01 12:20:20 UTC  CROP  P21 P21_c03.jpg scan_box=1153,1840,1295,1887 size=700x232
2026-12-01 12:21:17 UTC  APPLY  places=24 changed=9 page_sha256=1a06d67b96987ca02f30c1a3226061eb32d114f970afb84d6399cea92335d98e answers_sha256=89a5fd23e14d5216012b092af71b07575e1e3922894981d170441076fe216a4f unknown_commands=0
2026-12-01 12:21:28 UTC  DONE  all conditions hold
2026-12-01 12:44:42 UTC  DONE  all conditions hold
2026-12-01 12:49:53 UTC  APPLY  places=24 changed=9 page_sha256=5ab58596646d5660c2c31b001b87b6ee901553a0dd260b47ed6aa960c47088e1 answers_sha256=063f829f09aa06d93f0ae4b5048936b9c26c17f2b40587af817e02c394421c70 unknown_commands=0
2026-12-01 12:49:53 UTC  DONE  all conditions hold
2026-12-01 12:50:11 UTC  DONE  all conditions hold
```
