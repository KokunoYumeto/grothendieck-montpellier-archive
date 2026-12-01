# How the run worked: R77_07_77_084

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R77_07_77_084

Page: cote 77, scan 84. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:00:46 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=16
2026-12-01 18:01:32 UTC  CROP  P01 P01_c01.jpg scan_box=515,24,786,123 size=700x256
2026-12-01 18:01:32 UTC  CROP  P02 P02_c01.jpg scan_box=773,240,987,331 size=700x298
2026-12-01 18:01:33 UTC  CROP  P04 P04_c01.jpg scan_box=1429,378,1553,461 size=700x469
2026-12-01 18:01:33 UTC  CROP  P07 P07_c01.jpg scan_box=881,457,1249,552 size=700x181
2026-12-01 18:01:33 UTC  CROP  P10 P10_c01.jpg scan_box=610,769,743,845 size=700x400
2026-12-01 18:01:34 UTC  CROP  P18 P18_c01.jpg scan_box=664,1270,866,1363 size=700x322
2026-12-01 18:01:34 UTC  CROP  P20 P20_c01.jpg scan_box=1220,1246,1485,1354 size=700x285
2026-12-01 18:01:34 UTC  CROP  P23 P23_c01.jpg scan_box=1193,1366,1508,1466 size=700x222
2026-12-01 18:01:35 UTC  CROP  P24 P24_c01.jpg scan_box=220,1476,723,1593 size=700x163
2026-12-01 18:01:35 UTC  CROP  P26 P26_c01.jpg scan_box=252,1538,812,1686 size=700x185
2026-12-01 18:01:35 UTC  CROP  P28 P28_c01.jpg scan_box=262,1750,462,1854 size=700x364
2026-12-01 18:01:35 UTC  CROP  P32 P32_c01.jpg scan_box=1280,1835,1543,1927 size=700x245
2026-12-01 18:01:36 UTC  CROP  P38 P38_c01.jpg scan_box=535,2153,644,2219 size=700x424
2026-12-01 18:01:36 UTC  CROP  P41 P41_c01.jpg scan_box=846,2194,1038,2285 size=700x332
2026-12-01 18:01:36 UTC  CROP  P43 P43_c01.jpg scan_box=1150,2199,1375,2275 size=700x236
2026-12-01 18:01:37 UTC  CROP  P46 P46_c01.jpg scan_box=15,1559,399,1914 size=700x647 on=page.jpg
2026-12-01 18:01:37 UTC  CROP  P46 P46_c02.jpg scan_box=19,2093,698,2345 size=700x260 on=page.jpg
2026-12-01 18:02:22 UTC  READINGS  places=16 letters=32 seen_sha256=7a04be8c2066396d6ccee51455d05871a57aa8d49f2872be13d81b1d514048c4
2026-12-01 18:03:16 UTC  CROP  P24 P24_c02.jpg scan_box=231,1470,390,1555 size=700x374
2026-12-01 18:04:53 UTC  APPLY  places=16 changed=7 page_sha256=00abb9362dd7fec653a37bd1e0235cc95136f098a86db019015449023fdc1d46 answers_sha256=fd7bd432aa5285931177533369e133229753d80941620f655baf524d8a751eed unknown_commands=0
2026-12-01 18:04:53 UTC  DONE  all conditions hold
2026-12-01 18:08:07 UTC  DONE  all conditions hold
```
