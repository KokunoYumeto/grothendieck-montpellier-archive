# How the run worked: Q157x2_48_157-2_240

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_48_157-2_240

Page: cote 157-2, scan 240. Written by tools/done.py from out/progress.log, 2026-12-03 16:27:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:58 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=20
2026-12-03 16:01:22 UTC  CROP  P01 P01_c01.jpg scan_box=1346,143,1631,231 size=700x216
2026-12-03 16:01:23 UTC  CROP  P04 P04_c01.jpg scan_box=1065,352,1259,442 size=700x325
2026-12-03 16:01:23 UTC  CROP  P05 P05_c01.jpg scan_box=604,456,711,529 size=700x478
2026-12-03 16:01:23 UTC  CROP  P08 P08_c01.jpg scan_box=1408,494,1611,597 size=700x355
2026-12-03 16:01:23 UTC  CROP  P11 P11_c01.jpg scan_box=772,1232,968,1323 size=700x325
2026-12-03 16:01:23 UTC  CROP  P14 P14_c01.jpg scan_box=1022,1411,1125,1493 size=700x557
2026-12-03 16:01:24 UTC  CROP  P15 P15_c01.jpg scan_box=1397,1491,1492,1571 size=700x589
2026-12-03 16:01:24 UTC  CROP  P18 P18_c01.jpg scan_box=522,1878,900,1999 size=700x224
2026-12-03 16:01:24 UTC  CROP  P18 P18_c02.jpg scan_box=888,1859,1318,1975 size=700x189
2026-12-03 16:01:25 UTC  CROP  P19 P19_c01.jpg scan_box=520,2116,933,2225 size=700x185
2026-12-03 16:01:25 UTC  CROP  P19 P19_c02.jpg scan_box=1282,2082,1652,2250 size=700x318
2026-12-03 16:01:25 UTC  CROP  P20 P20_c01.jpg scan_box=416,2256,543,2338 size=700x452
2026-12-03 16:01:25 UTC  CROP  P21 P21_c01.jpg scan_box=35,1194,399,1512 size=700x612
2026-12-03 16:03:45 UTC  CROP  P21 P21_c02.jpg scan_box=255,1104,499,1300 size=700x562 on=page.jpg
2026-12-03 16:04:32 UTC  READINGS  places=11 letters=11 seen_sha256=768988229bcbb0352adb31084661c80537bdeec0485765edb614669f7e695a4a
2026-12-03 16:08:07 UTC  APPLY  places=11 changed=6 page_sha256=d0856139165cfa0de9405137fab93458673b115731ffb5b924d67dc0fe635d0f answers_sha256=705c3e79e015c0ae48bd13ac96d3ff76ce71520b5ed9bdd469603eae78d5b7cc unknown_commands=0
2026-12-03 16:08:07 UTC  DONE  all conditions hold
2026-12-03 16:27:41 UTC  DONE  all conditions hold
```
