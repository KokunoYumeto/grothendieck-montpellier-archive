# How the run worked: Q157x2_47_157-2_233

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_47_157-2_233

Page: cote 157-2, scan 233. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:25 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=23
2026-12-03 15:47:28 UTC  CROP  P01 P01_c01.jpg scan_box=679,176,1009,266 size=700x191
2026-12-03 15:47:29 UTC  CROP  P02 P02_c01.jpg scan_box=627,518,754,597 size=700x435
2026-12-03 15:47:29 UTC  CROP  P04 P04_c01.jpg scan_box=1114,590,1388,723 size=700x340
2026-12-03 15:47:30 UTC  CROP  P05 P05_c01.jpg scan_box=250,703,785,811 size=700x141
2026-12-03 15:47:30 UTC  CROP  P07 P07_c01.jpg scan_box=679,794,939,883 size=700x240
2026-12-03 15:47:31 UTC  CROP  P08 P08_c01.jpg scan_box=982,764,1656,857 size=700x97
2026-12-03 15:47:32 UTC  CROP  P11 P11_c01.jpg scan_box=1145,1023,1394,1132 size=700x306
2026-12-03 15:47:32 UTC  CROP  P15 P15_c01.jpg scan_box=1177,1402,1476,1507 size=700x246
2026-12-03 15:47:33 UTC  CROP  P15 P15_c02.jpg scan_box=803,1472,1104,1538 size=700x153
2026-12-03 15:47:33 UTC  CROP  P18 P18_c01.jpg scan_box=840,1795,1059,1875 size=700x256
2026-12-03 15:47:34 UTC  CROP  P20 P20_c01.jpg scan_box=530,2021,737,2094 size=700x247
2026-12-03 15:47:35 UTC  CROP  P22 P22_c01.jpg scan_box=649,2058,883,2226 size=700x503
2026-12-03 15:47:35 UTC  CROP  P22 P22_c02.jpg scan_box=893,2086,1012,2212 size=661x700
2026-12-03 15:47:36 UTC  CROP  P23 P23_c01.jpg scan_box=924,2250,1644,2332 size=700x80
2026-12-03 15:49:04 UTC  READINGS  places=12 letters=12 seen_sha256=15691e10cb9f5ec05189200234170b91c6aad0d852c3353ffe74ce0a2e97b6f3
2026-12-03 15:51:43 UTC  CROP  P04 P04_c02.jpg scan_box=1264,595,1373,686 size=700x584
2026-12-03 15:51:44 UTC  CROP  P04 P04_c03.jpg scan_box=1120,617,1200,683 size=700x578
2026-12-03 15:51:44 UTC  CROP  P11 P11_c02.jpg scan_box=560,1039,767,1117 size=700x264
2026-12-03 15:51:45 UTC  CROP  P15 P15_c03.jpg scan_box=573,1403,814,1487 size=700x244
2026-12-03 15:52:59 UTC  APPLY  places=12 changed=6 page_sha256=8449dea403a013f6507a1a55622dc39f2d9843494ec6f7a41dee36ca19dc7248 answers_sha256=19ce0d774c06a7e90b7f291699a209c90cad71471202b857aed184c02ba7dca7 unknown_commands=0
2026-12-03 15:53:00 UTC  DONE  all conditions hold
```
