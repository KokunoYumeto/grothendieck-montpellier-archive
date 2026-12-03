# How the run worked: Q157x5_77_157-5_385

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_77_157-5_385

Page: cote 157-5, scan 385. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:23 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=15
2026-12-03 20:12:44 UTC  CROP  P01 P01_c01.jpg scan_box=1154,78,1392,194 size=700x341
2026-12-03 20:12:44 UTC  CROP  P05 P05_c01.jpg scan_box=767,726,998,814 size=700x267
2026-12-03 20:12:44 UTC  CROP  P07 P07_c01.jpg scan_box=643,888,966,1045 size=700x340
2026-12-03 20:12:44 UTC  CROP  P08 P08_c01.jpg scan_box=546,1136,880,1308 size=700x360
2026-12-03 20:12:44 UTC  CROP  P08 P08_c02.jpg scan_box=643,1159,1198,1434 size=700x347
2026-12-03 20:12:45 UTC  CROP  X01 X01_c01.jpg scan_box=679,1525,1028,1700 size=700x351 on=G04
2026-12-03 20:12:45 UTC  CROP  P11 P11_c01.jpg scan_box=839,1881,1051,2012 size=700x433
2026-12-03 20:12:45 UTC  CROP  P12 P12_c01.jpg scan_box=804,2000,1171,2118 size=700x225
2026-12-03 20:12:45 UTC  CROP  P13 P13_c01.jpg scan_box=1392,1979,1641,2067 size=700x247
2026-12-03 20:12:45 UTC  CROP  P15 P15_c01.jpg scan_box=584,2228,1191,2354 size=700x145
2026-12-03 20:13:02 UTC  READINGS  places=7 letters=7 seen_sha256=d3153a70ec2a11103263c8c1682f567e585cc9ec00809a4e1529cae0d65afb2a
2026-12-03 20:13:42 UTC  APPLY  places=7 changed=6 page_sha256=e5d8e4aec7afca793d59124e09cfedd7d37484bd4c4ec35fa9d55f8aeae9ed1c answers_sha256=b0c6e2aba8efc132a61fedf2001319d9acf96ecf33dfcc3fec1508df2a12c297 unknown_commands=0
2026-12-03 20:13:42 UTC  DONE  all conditions hold
2026-12-03 20:17:29 UTC  APPLY  places=7 changed=6 page_sha256=e5d8e4aec7afca793d59124e09cfedd7d37484bd4c4ec35fa9d55f8aeae9ed1c answers_sha256=65ae63c462d37675a6090472bf85e938a1999efc2dae2a4e77d1179de0bac666 unknown_commands=0
2026-12-03 20:17:29 UTC  DONE  all conditions hold
2026-12-03 20:18:02 UTC  DONE  all conditions hold
```
