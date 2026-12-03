# How the run worked: Q93_07_93_177

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_07_93_177

Page: cote 93, scan 177. Written by tools/done.py from out/progress.log, 2026-12-03 09:07:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:53:48 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=27
2026-12-03 08:55:00 UTC  CROP  P01 P01_c01.jpg scan_box=303,58,805,139 size=700x113
2026-12-03 08:55:00 UTC  CROP  P04 P04_c01.jpg scan_box=758,153,1002,221 size=700x195
2026-12-03 08:55:00 UTC  CROP  P07 P07_c01.jpg scan_box=908,327,1005,397 size=700x505
2026-12-03 08:55:00 UTC  CROP  P09 P09_c01.jpg scan_box=334,412,710,503 size=700x169
2026-12-03 08:55:00 UTC  CROP  P10 P10_c01.jpg scan_box=1440,416,1598,476 size=700x266
2026-12-03 08:55:00 UTC  CROP  P12 P12_c01.jpg scan_box=335,630,419,686 size=700x467
2026-12-03 08:55:00 UTC  CROP  P14 P14_c01.jpg scan_box=329,801,495,901 size=700x422
2026-12-03 08:55:01 UTC  CROP  P15 P15_c01.jpg scan_box=841,850,1097,948 size=700x268
2026-12-03 08:55:01 UTC  CROP  P17 P17_c01.jpg scan_box=1203,1008,1438,1089 size=700x241
2026-12-03 08:55:01 UTC  CROP  P19 P19_c01.jpg scan_box=635,1199,839,1287 size=700x302 on=G04
2026-12-03 08:55:01 UTC  CROP  P23 P23_c01.jpg scan_box=355,1557,497,1644 size=700x429
2026-12-03 08:55:01 UTC  CROP  P25 P25_c01.jpg scan_box=1293,1688,1394,1750 size=700x430
2026-12-03 08:55:01 UTC  CROP  P26 P26_c01.jpg scan_box=1243,1869,1339,1950 size=700x591
2026-12-03 08:55:01 UTC  CROP  P27 P27_c01.jpg scan_box=670,1949,893,2039 size=700x283
2026-12-03 08:55:02 UTC  CROP  X01 X01_c01.jpg scan_box=1272,1329,1379,1404 size=700x491 on=G04
2026-12-03 08:56:29 UTC  CROP  P20 P20_c01.jpg scan_box=878,1268,1002,1364 size=700x542 on=G04
2026-12-03 08:57:15 UTC  READINGS  places=14 letters=28 seen_sha256=bc645fc54be9b657dc278bd8b4ff16e8cc24958261f6f0ebe0a00213ec8ace14
2026-12-03 09:02:18 UTC  APPLY  places=14 changed=5 page_sha256=510fb8d0399f96800ca1e140e85f836c9ffd7c0a7f8ee2c1420c59791e9d5c8f answers_sha256=5b9c0a6774ca98ef44fcaf2162f5c3ece596c47ddd1f90c2a5e4e1eff3119934 unknown_commands=0
2026-12-03 09:02:18 UTC  DONE  all conditions hold
2026-12-03 09:07:08 UTC  DONE  all conditions hold
```
