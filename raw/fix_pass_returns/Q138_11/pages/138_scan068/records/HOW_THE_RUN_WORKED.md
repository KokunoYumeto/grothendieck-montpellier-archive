# How the run worked: Q138_11_138_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_11_138_068

Page: cote 138, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 08:45:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:37:05 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=8
2026-12-03 08:38:28 UTC  CROP  P01 P01_c01.jpg scan_box=675,236,1130,338 size=700x157
2026-12-03 08:38:29 UTC  CROP  P02 P02_c01.jpg scan_box=949,496,1282,596 size=700x210
2026-12-03 08:38:29 UTC  CROP  P05 P05_c01.jpg scan_box=1173,774,1389,883 size=700x353
2026-12-03 08:38:29 UTC  CROP  P05 P05_c02.jpg scan_box=1553,891,1647,984 size=700x693
2026-12-03 08:38:30 UTC  CROP  P08 P08_c01.jpg scan_box=537,1000,895,1146 size=700x285
2026-12-03 08:38:30 UTC  CROP  P08 P08_c02.jpg scan_box=704,1147,1179,1263 size=700x171
2026-12-03 08:38:30 UTC  CROP  P08 P08_c03.jpg scan_box=503,1332,1273,1469 size=700x125
2026-12-03 08:38:31 UTC  CROP  P08 P08_c04.jpg scan_box=1072,1627,1662,1725 size=700x116
2026-12-03 08:38:31 UTC  CROP  P08 P08_c05.jpg scan_box=360,2019,1001,2116 size=700x106
2026-12-03 08:38:32 UTC  CROP  P08 P08_c06.jpg scan_box=35,2158,254,2295 size=700x438
2026-12-03 08:38:32 UTC  CROP  P10 P10_c01.jpg scan_box=33,2120,249,2234 size=700x369
2026-12-03 08:39:20 UTC  CROP  P08 P08_c07.jpg scan_box=294,2145,461,2276 size=700x549
2026-12-03 08:39:20 UTC  CROP  P10 P10_c02.jpg scan_box=29,1868,332,2229 size=588x700 on=G04
2026-12-03 08:40:26 UTC  READINGS  places=10 letters=20 seen_sha256=fc43540904199ea399abd6855f05b08a0325fb37cdc8354a00b99c9076924b7e
2026-12-03 08:44:18 UTC  APPLY-STOPPED  rows P08 and P10 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:45:03 UTC  APPLY  places=10 changed=4 page_sha256=7775a27a859a360ea254bdc1a299973a06c214121be55c2c4e26a68063f9957e answers_sha256=15496da13e8c22d77b2f86d955e0bf2e609ea2262bf4bb20e41d513c803b968a unknown_commands=0
2026-12-03 08:45:03 UTC  DONE  all conditions hold
```
