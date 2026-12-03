# How the run worked: Q157x5a_18_157-5_616

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_18_157-5_616

Page: cote 157-5, scan 616. Written by tools/done.py from out/progress.log, 2026-12-03 17:05:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:59:36 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=22
2026-12-03 17:00:45 UTC  CROP  P01 P01_c01.jpg scan_box=460,76,798,179 size=700x213
2026-12-03 17:00:46 UTC  CROP  P03 P03_c01.jpg scan_box=1266,370,1371,481 size=662x700
2026-12-03 17:00:46 UTC  CROP  P09 P09_c01.jpg scan_box=891,967,1148,1091 size=700x338
2026-12-03 17:00:46 UTC  CROP  P10 P10_c01.jpg scan_box=1055,1077,1365,1276 size=700x449
2026-12-03 17:00:46 UTC  CROP  P10 P10_c02.jpg scan_box=1055,1082,1157,1172 size=700x618
2026-12-03 17:00:46 UTC  CROP  P12 P12_c01.jpg scan_box=896,1251,1092,1342 size=700x325
2026-12-03 17:00:47 UTC  CROP  P15 P15_c01.jpg scan_box=652,1510,1058,1593 size=700x143
2026-12-03 17:00:47 UTC  CROP  P17 P17_c01.jpg scan_box=1053,1566,1138,1645 size=700x651
2026-12-03 17:00:47 UTC  CROP  P20 P20_c01.jpg scan_box=323,1890,493,1980 size=700x371
2026-12-03 17:00:47 UTC  CROP  P21 P21_c01.jpg scan_box=511,1984,865,2115 size=700x259
2026-12-03 17:00:48 UTC  CROP  P21 P21_c02.jpg scan_box=1274,2037,1390,2133 size=700x579
2026-12-03 17:02:16 UTC  CROP  P04 P04_c01.jpg scan_box=1414,373,1515,483 size=643x700 on=G01
2026-12-03 17:02:17 UTC  READINGS  places=9 letters=9 seen_sha256=40017c4639ca70e4cd1b43c1dff9e9f70a63761da3e4f5eefe99a53675c3c4a9
2026-12-03 17:04:22 UTC  CROP  P02 P02_c01.jpg scan_box=1276,244,1499,314 size=700x220 on=G01
2026-12-03 17:05:07 UTC  APPLY  places=9 changed=5 page_sha256=81d9b29ff2757ce8f9f66bc771832f9ef3c268a3b44236c68fd391c3f604ea15 answers_sha256=09f2e4b8b35b309f4f8b1a214379a99d738a7d92fcd09cc0567e572ad95dedf2 unknown_commands=0
2026-12-03 17:05:07 UTC  DONE  all conditions hold
```
