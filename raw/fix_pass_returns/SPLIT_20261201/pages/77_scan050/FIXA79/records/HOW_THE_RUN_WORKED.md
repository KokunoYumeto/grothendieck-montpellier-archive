# How the run worked: FIXA79_77_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA79_77_050

Page: cote 77, scan 50. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:19:43 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=11
2026-12-01 15:20:09 UTC  CROP  P01 P01_c01.jpg scan_box=550,44,658,116 size=700x467
2026-12-01 15:20:09 UTC  CROP  P01 P01_c02.jpg scan_box=1256,28,1401,127 size=700x478
2026-12-01 15:20:09 UTC  CROP  P01 P01_c03.jpg scan_box=995,113,1225,204 size=700x277
2026-12-01 15:20:09 UTC  CROP  P01 P01_c04.jpg scan_box=1264,113,1530,205 size=700x242
2026-12-01 15:20:09 UTC  CROP  P01 P01_c05.jpg scan_box=278,246,527,327 size=700x228
2026-12-01 15:20:09 UTC  CROP  P02 P02_c01.jpg scan_box=542,322,799,429 size=700x291
2026-12-01 15:20:09 UTC  CROP  P03 P03_c01.jpg scan_box=1395,393,1649,486 size=700x256
2026-12-01 15:20:09 UTC  CROP  P05 P05_c01.jpg scan_box=277,627,374,719 size=700x664
2026-12-01 15:20:09 UTC  CROP  P06 P06_c01.jpg scan_box=522,618,604,692 size=700x632
2026-12-01 15:20:09 UTC  CROP  P08 P08_c01.jpg scan_box=274,882,810,1017 size=700x176
2026-12-01 15:20:09 UTC  CROP  P08 P08_c02.jpg scan_box=874,851,1114,989 size=700x402
2026-12-01 15:20:09 UTC  CROP  P08 P08_c03.jpg scan_box=1137,849,1477,1001 size=700x313
2026-12-01 15:20:10 UTC  CROP  P09 P09_c01.jpg scan_box=659,1115,1096,1267 size=700x243
2026-12-01 15:20:10 UTC  CROP  P09 P09_c02.jpg scan_box=1090,1087,1530,1226 size=700x221
2026-12-01 15:20:10 UTC  CROP  P09 P09_c03.jpg scan_box=613,1260,977,1351 size=700x175
2026-12-01 15:20:10 UTC  CROP  P10 P10_c01.jpg scan_box=258,1374,1097,1489 size=700x96
2026-12-01 15:20:10 UTC  CROP  P11 P11_c01.jpg scan_box=603,1508,983,1622 size=700x210
2026-12-01 15:20:10 UTC  CROP  P11 P11_c02.jpg scan_box=956,1491,1255,1608 size=700x274
2026-12-01 15:20:10 UTC  CROP  P15 P15_c01.jpg scan_box=300,1859,569,1969 size=700x286
2026-12-01 15:20:25 UTC  CROP  P18 P18_c01.jpg scan_box=27,1263,267,1471 size=700x607 on=page.jpg
2026-12-01 15:20:26 UTC  CROP  P11 P11_c03.jpg scan_box=1019,1482,1114,1583 size=658x700
2026-12-01 15:20:26 UTC  CROP  P09 P09_c04.jpg scan_box=665,1146,1004,1233 size=700x180
2026-12-01 15:20:26 UTC  CROP  P03 P03_c02.jpg scan_box=1456,396,1606,485 size=700x415
2026-12-01 15:20:53 UTC  READINGS  places=12 letters=22 seen_sha256=3baf56b4924c9688a04f82f857eb6820b716e8c3702a1de782a960764f85b20d
2026-12-01 15:21:56 UTC  APPLY  places=12 changed=7 page_sha256=53a3156fc2991a4646ff985de796f76444fc73eac87a9e73137b7426888d012b answers_sha256=7e557f19daf2ca27214adf463ae19e3534eb3b943284be703fc7fa814ea298f9 unknown_commands=0
2026-12-01 15:22:37 UTC  APPLY  places=12 changed=7 page_sha256=657353d69b03c0752d94b04fe1e90675a947c4863244476ff1e7fd8dd340dc99 answers_sha256=795059e11a145cc887097792ac34c25826921db0079a8809424b35df1a51f418 unknown_commands=0
2026-12-01 15:22:38 UTC  DONE  all conditions hold
2026-12-01 15:43:08 UTC  DONE  all conditions hold
```
