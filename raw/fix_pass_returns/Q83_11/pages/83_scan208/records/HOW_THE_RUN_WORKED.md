# How the run worked: Q83_11_83_208

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_11_83_208

Page: cote 83, scan 208. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| mine | 15 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 10 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:54 UTC  PLACES  places=19 pictures=9 his=0 placed_by_map=56
2026-12-03 15:36:02 UTC  CROP  P17 P17_c01.jpg scan_box=245,566,347,624 size=700x398
2026-12-03 15:36:03 UTC  CROP  P18 P18_c01.jpg scan_box=1555,573,1629,621 size=700x454
2026-12-03 15:36:03 UTC  CROP  P21 P21_c01.jpg scan_box=1130,645,1298,693 size=700x200
2026-12-03 15:36:04 UTC  CROP  P22 P22_c01.jpg scan_box=332,668,952,732 size=700x72
2026-12-03 15:36:04 UTC  CROP  P23 P23_c01.jpg scan_box=174,715,442,765 size=700x131
2026-12-03 15:36:05 UTC  CROP  P26 P26_c01.jpg scan_box=1537,710,1601,765 size=700x602
2026-12-03 15:36:05 UTC  CROP  P27 P27_c01.jpg scan_box=1369,753,1453,807 size=700x450
2026-12-03 15:36:05 UTC  CROP  P28 P28_c01.jpg scan_box=359,795,545,836 size=700x154
2026-12-03 15:36:06 UTC  CROP  P29 P29_c01.jpg scan_box=1220,790,1491,840 size=700x129
2026-12-03 15:36:06 UTC  CROP  P35 P35_c01.jpg scan_box=384,1081,591,1147 size=700x223
2026-12-03 15:36:06 UTC  CROP  P36 P36_c01.jpg scan_box=1330,1077,1637,1144 size=700x153
2026-12-03 15:36:07 UTC  CROP  P37 P37_c01.jpg scan_box=840,1130,903,1180 size=700x556
2026-12-03 15:36:07 UTC  CROP  P40 P40_c01.jpg scan_box=1332,1220,1472,1265 size=700x225
2026-12-03 15:36:07 UTC  CROP  P45 P45_c01.jpg scan_box=1273,1352,1371,1406 size=700x386
2026-12-03 15:36:07 UTC  CROP  P49 P49_c01.jpg scan_box=179,1536,572,1601 size=700x116
2026-12-03 15:36:08 UTC  CROP  P51 P51_c01.jpg scan_box=507,1629,878,1673 size=700x83
2026-12-03 15:36:08 UTC  CROP  P52 P52_c01.jpg scan_box=1589,1625,1677,1678 size=700x422
2026-12-03 15:36:08 UTC  CROP  P55 P55_c01.jpg scan_box=1355,1686,1680,1749 size=700x136
2026-12-03 15:36:08 UTC  CROP  P60 P60_c01.jpg scan_box=58,1248,136,1299 size=700x458 on=G07
2026-12-03 15:38:24 UTC  READINGS  places=19 letters=19 seen_sha256=e28bd8e49e44cec52c092d87d679adcbf011edde3732175f53db883cba547f1f
2026-12-03 15:41:11 UTC  CROP  P35 P35_c02.jpg scan_box=656,1030,823,1086 size=700x235
2026-12-03 15:41:12 UTC  CROP  P40 P40_c02.jpg scan_box=1468,1210,1598,1264 size=700x291
2026-12-03 15:46:29 UTC  APPLY  places=19 changed=19 page_sha256=40e86f1cd7d6a34f305de3e2e332cbabc6f5c2d2a4d086763266accdc61f8666 answers_sha256=64eee954defdf6282bda981d16c5d5be5c90b776f9dbc0586fc444c742b56700 unknown_commands=0
2026-12-03 15:46:29 UTC  DONE  all conditions hold
2026-12-03 15:47:09 UTC  DONE  all conditions hold
```
