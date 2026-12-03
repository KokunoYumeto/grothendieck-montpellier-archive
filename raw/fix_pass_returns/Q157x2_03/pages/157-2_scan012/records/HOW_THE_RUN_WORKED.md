# How the run worked: Q157x2_03_157-2_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_03_157-2_012

Page: cote 157-2, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 18:39:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 2 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:34:21 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=22
2026-12-03 18:34:57 UTC  CROP  P01 P01_c01.jpg scan_box=1001,155,1466,278 size=700x185
2026-12-03 18:34:57 UTC  CROP  P01 P01_c02.jpg scan_box=1426,289,1655,391 size=700x312
2026-12-03 18:34:57 UTC  CROP  P04 P04_c01.jpg scan_box=1344,618,1661,727 size=700x241
2026-12-03 18:34:58 UTC  CROP  P04 P04_c02.jpg scan_box=1345,831,1665,926 size=700x208
2026-12-03 18:34:58 UTC  CROP  P05 P05_c01.jpg scan_box=1222,973,1483,1068 size=700x255
2026-12-03 18:34:58 UTC  CROP  P08 P08_c01.jpg scan_box=1440,1212,1566,1266 size=700x300
2026-12-03 18:34:58 UTC  CROP  P13 P13_c01.jpg scan_box=1487,1559,1644,1636 size=700x343
2026-12-03 18:34:58 UTC  CROP  P15 P15_c01.jpg scan_box=279,1792,1271,1898 size=700x75
2026-12-03 18:34:58 UTC  CROP  P16 P16_c01.jpg scan_box=682,1842,1001,1930 size=700x193
2026-12-03 18:34:59 UTC  CROP  P18 P18_c01.jpg scan_box=508,2013,610,2104 size=700x625
2026-12-03 18:34:59 UTC  CROP  P19 P19_c01.jpg scan_box=1358,2088,1544,2165 size=700x290
2026-12-03 18:34:59 UTC  CROP  P20 P20_c01.jpg scan_box=1210,2150,1570,2260 size=700x214
2026-12-03 18:35:56 UTC  READINGS  places=10 letters=10 seen_sha256=820c5c903aa29ce1911b7f6c49703f6c9b4447c44b98e864c903a5e39c89fd2a
2026-12-03 18:37:24 UTC  CROP  P04 P04_c03.jpg scan_box=658,661,772,737 size=700x467
2026-12-03 18:37:24 UTC  CROP  P04 P04_c04.jpg scan_box=991,654,1111,728 size=700x432
2026-12-03 18:37:24 UTC  CROP-REFUSED  P01 used=14 cap=14
2026-12-03 18:37:24 UTC  CROP-REFUSED  P13 used=14 cap=14
2026-12-03 18:39:05 UTC  APPLY  places=10 changed=9 page_sha256=82adaf0028bf8cb44ba3890fd8337badd45fa21f82526d154baf27adbcaeab7a answers_sha256=f038e07ef21343ef358d0a7583040e7aa39da16073bfe4cb2c30a28a1439ddee unknown_commands=0
2026-12-03 18:39:05 UTC  DONE  all conditions hold
```
