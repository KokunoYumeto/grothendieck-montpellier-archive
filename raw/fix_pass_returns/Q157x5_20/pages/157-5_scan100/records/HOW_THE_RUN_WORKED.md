# How the run worked: Q157x5_20_157-5_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_20_157-5_100

Page: cote 157-5, scan 100. Written by tools/done.py from out/progress.log, 2026-12-03 18:13:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:09:31 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=12
2026-12-03 18:10:14 UTC  CROP  P01 P01_c01.jpg scan_box=196,52,491,177 size=700x297
2026-12-03 18:10:14 UTC  CROP  P02 P02_c01.jpg scan_box=773,161,1169,247 size=700x152
2026-12-03 18:10:14 UTC  CROP  P04 P04_c01.jpg scan_box=990,981,1241,1072 size=700x254
2026-12-03 18:10:15 UTC  CROP  P05 P05_c01.jpg scan_box=389,1234,597,1314 size=700x269
2026-12-03 18:10:15 UTC  CROP  P10 P10_c01.jpg scan_box=712,1790,914,1881 size=700x315
2026-12-03 18:10:15 UTC  CROP  P11 P11_c01.jpg scan_box=1341,2015,1487,2098 size=700x398
2026-12-03 18:10:15 UTC  CROP  P12 P12_c01.jpg scan_box=814,2097,1238,2224 size=700x210
2026-12-03 18:11:25 UTC  READINGS  places=7 letters=7 seen_sha256=f55f7cabd9e1ce5becaafca15a6c22376859a0b42a8f36e483295e6a7acdf5a1
2026-12-03 18:12:56 UTC  CROP  X01 X01_c01.jpg scan_box=688,336,921,424 size=700x264 on=page.jpg
2026-12-03 18:12:56 UTC  CROP  X02 X02_c01.jpg scan_box=1252,2093,1545,2200 size=700x256 on=G03
2026-12-03 18:13:47 UTC  APPLY  places=7 changed=7 page_sha256=a71d99afcc41a3f930097bee71ad4cae828df1c9af2c9396aa50408dafaea874 answers_sha256=0732b17f1c1bad7ee32b4f24528602025b4c5f46eec4e86cc4271e41c3bba89a unknown_commands=0
2026-12-03 18:13:47 UTC  DONE  all conditions hold
```
