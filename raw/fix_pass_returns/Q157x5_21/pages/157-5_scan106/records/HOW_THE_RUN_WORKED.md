# How the run worked: Q157x5_21_157-5_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_21_157-5_106

Page: cote 157-5, scan 106. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:10:23 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=14
2026-12-03 20:10:31 UTC  CROP  P01 P01_c01.jpg scan_box=626,131,1083,263 size=700x202
2026-12-03 20:10:31 UTC  CROP  P03 P03_c01.jpg scan_box=220,429,474,556 size=700x350
2026-12-03 20:10:32 UTC  CROP  P03 P03_c02.jpg scan_box=499,359,1258,536 size=700x163
2026-12-03 20:10:32 UTC  CROP  P04 P04_c01.jpg scan_box=530,658,875,777 size=700x241
2026-12-03 20:10:32 UTC  CROP  P07 P07_c01.jpg scan_box=580,966,1092,1184 size=700x298
2026-12-03 20:10:32 UTC  CROP  P07 P07_c02.jpg scan_box=1084,917,1660,1042 size=700x152
2026-12-03 20:10:32 UTC  CROP  P07 P07_c03.jpg scan_box=1406,1013,1660,1162 size=700x411
2026-12-03 20:10:32 UTC  CROP  P07 P07_c04.jpg scan_box=802,1089,1210,1238 size=700x256
2026-12-03 20:10:32 UTC  CROP  P08 P08_c01.jpg scan_box=594,1329,1034,1469 size=700x223
2026-12-03 20:10:32 UTC  CROP  P08 P08_c02.jpg scan_box=1252,1283,1634,1426 size=700x262
2026-12-03 20:10:32 UTC  CROP  P10 P10_c01.jpg scan_box=1244,1642,1527,1771 size=700x319
2026-12-03 20:10:32 UTC  CROP  P11 P11_c01.jpg scan_box=1063,1801,1631,1984 size=700x226
2026-12-03 20:10:32 UTC  CROP  P11 P11_c02.jpg scan_box=263,2013,687,2145 size=700x218
2026-12-03 20:10:33 UTC  CROP  P14 P14_c01.jpg scan_box=417,2212,884,2324 size=700x168
2026-12-03 20:10:33 UTC  CROP  P12 P12_c01.jpg scan_box=1275,1927,1676,2084 size=700x274
2026-12-03 20:10:33 UTC  CROP  P13 P13_c01.jpg scan_box=499,2080,1199,2240 size=700x160
2026-12-03 20:10:56 UTC  READINGS  places=10 letters=10 seen_sha256=5f667768818087245819855ec8142ebbc7e1517af08c12d08ede6813fa78a001
2026-12-03 20:11:31 UTC  APPLY  places=10 changed=9 page_sha256=7a75b2e31b00882163b157570a1b7addec1d4edf835ede97f47085108ea840ce answers_sha256=83e96b55aa3e9cb3d997cbbff334e733726b0eefdd2c996a2036e732aafaf3c6 unknown_commands=0
2026-12-03 20:11:31 UTC  DONE  all conditions hold
2026-12-03 20:14:52 UTC  DONE  all conditions hold
```
