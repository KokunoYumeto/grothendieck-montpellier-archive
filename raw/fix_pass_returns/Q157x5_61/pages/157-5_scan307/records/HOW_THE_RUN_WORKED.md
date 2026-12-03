# How the run worked: Q157x5_61_157-5_307

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_61_157-5_307

Page: cote 157-5, scan 307. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:47 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=15
2026-12-03 15:14:38 UTC  CROP  P01 P01_c01.jpg scan_box=649,205,923,288 size=700x212
2026-12-03 15:14:38 UTC  CROP  P03 P03_c01.jpg scan_box=789,693,891,805 size=638x700
2026-12-03 15:14:39 UTC  CROP  P03 P03_c02.jpg scan_box=1001,834,1283,954 size=700x298
2026-12-03 15:14:39 UTC  CROP  P04 P04_c01.jpg scan_box=246,1294,421,1381 size=700x348
2026-12-03 15:14:39 UTC  CROP  P05 P05_c01.jpg scan_box=1482,1177,1665,1285 size=700x413
2026-12-03 15:14:39 UTC  CROP  P07 P07_c01.jpg scan_box=950,1419,1154,1584 size=700x566
2026-12-03 15:14:40 UTC  CROP  P07 P07_c02.jpg scan_box=259,1465,470,1579 size=700x378
2026-12-03 15:14:40 UTC  CROP  P10 P10_c01.jpg scan_box=382,1730,778,1826 size=700x170
2026-12-03 15:14:40 UTC  CROP  P11 P11_c01.jpg scan_box=374,1851,489,1951 size=700x609
2026-12-03 15:14:40 UTC  CROP  P15 P15_c01.jpg scan_box=591,2123,909,2212 size=700x196
2026-12-03 15:15:51 UTC  READINGS  places=8 letters=8 seen_sha256=83ab46cba27cd1086697e3c28f62ac8b3e89e67b2fb06611b8ceef7c987157bd
2026-12-03 15:16:50 UTC  CROP  P07 P07_c03.jpg scan_box=823,1450,965,1519 size=700x340
2026-12-03 15:17:25 UTC  APPLY  places=8 changed=8 page_sha256=ad7931a8aec03d195fb9b86ac7f9bf914e710ce5b4bfbd621511f041e103821f answers_sha256=a1aed1076b22538490467fdce1e89a053b24b3ffbc4e57ab9a4f0d191ff62689 unknown_commands=0
2026-12-03 15:17:25 UTC  DONE  all conditions hold
```
