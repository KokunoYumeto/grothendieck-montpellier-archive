# How the run worked: Q157x4_52_157-4_260

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_52_157-4_260

Page: cote 157-4, scan 260. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:58:36 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=22
2026-12-03 14:59:25 UTC  CROP  P02 P02_c01.jpg scan_box=1093,220,1237,306 size=700x418
2026-12-03 14:59:25 UTC  CROP  P03 P03_c01.jpg scan_box=542,338,752,413 size=700x250
2026-12-03 14:59:26 UTC  CROP  P04 P04_c01.jpg scan_box=943,287,1297,400 size=700x223
2026-12-03 14:59:26 UTC  CROP  P06 P06_c01.jpg scan_box=929,461,1355,534 size=700x120
2026-12-03 14:59:27 UTC  CROP  P07 P07_c01.jpg scan_box=1450,445,1596,538 size=700x446
2026-12-03 14:59:27 UTC  CROP  P10 P10_c01.jpg scan_box=602,719,1171,817 size=700x121
2026-12-03 14:59:28 UTC  CROP  P10 P10_c02.jpg scan_box=1170,702,1646,816 size=700x168
2026-12-03 14:59:28 UTC  CROP  P12 P12_c01.jpg scan_box=394,1064,635,1178 size=700x331
2026-12-03 14:59:29 UTC  CROP  P19 P19_c01.jpg scan_box=243,1847,597,1979 size=700x261
2026-12-03 14:59:29 UTC  CROP  P20 P20_c01.jpg scan_box=386,1973,981,2132 size=700x187
2026-12-03 14:59:30 UTC  CROP  P20 P20_c02.jpg scan_box=871,1908,1656,2044 size=700x121
2026-12-03 14:59:30 UTC  CROP  P21 P21_c01.jpg scan_box=462,2155,835,2245 size=700x169
2026-12-03 14:59:31 UTC  CROP  P23 P23_c01.jpg scan_box=19,223,323,901 size=314x700
2026-12-03 14:59:31 UTC  CROP  P24 P24_c01.jpg scan_box=31,1673,279,2076 size=431x700
2026-12-03 15:01:29 UTC  READINGS  places=12 letters=12 seen_sha256=9ac64227adb04f32734fb59884933da77ffc6c44c4952610e9afb73d8c20a085
2026-12-03 15:04:23 UTC  APPLY  places=12 changed=10 page_sha256=d941c8d015b141f9823c5758f7be120453123d69d982192393cad735e2f56c00 answers_sha256=8319732dc1017ba5a497d9ba53c7bf13f9843f68a4485cfa7962c3d13317ab97 unknown_commands=0
2026-12-03 15:04:23 UTC  DONE  all conditions hold
```
