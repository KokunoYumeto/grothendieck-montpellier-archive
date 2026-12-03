# How the run worked: Q156x9_14_156-9_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_14_156-9_068

Page: cote 156-9, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:13 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=16
2026-12-03 15:17:08 UTC  CROP  P01 P01_c01.jpg scan_box=267,143,368,242 size=700x686
2026-12-03 15:17:09 UTC  CROP  P02 P02_c01.jpg scan_box=470,228,684,306 size=700x255
2026-12-03 15:17:09 UTC  CROP  P03 P03_c01.jpg scan_box=298,382,395,457 size=700x541
2026-12-03 15:17:10 UTC  CROP  P05 P05_c01.jpg scan_box=287,697,858,800 size=700x126
2026-12-03 15:17:11 UTC  CROP  P06 P06_c01.jpg scan_box=295,797,540,891 size=700x269
2026-12-03 15:17:11 UTC  CROP  P06 P06_c02.jpg scan_box=559,773,838,870 size=700x243
2026-12-03 15:17:12 UTC  CROP  P07 P07_c01.jpg scan_box=1213,750,1527,844 size=700x210
2026-12-03 15:17:13 UTC  CROP  P08 P08_c01.jpg scan_box=1337,886,1515,960 size=700x291
2026-12-03 15:17:13 UTC  CROP  P09 P09_c01.jpg scan_box=446,1116,569,1189 size=700x415
2026-12-03 15:17:14 UTC  CROP  P10 P10_c01.jpg scan_box=277,1341,499,1413 size=700x227
2026-12-03 15:17:15 UTC  CROP  P12 P12_c01.jpg scan_box=601,1801,881,1897 size=700x240
2026-12-03 15:17:15 UTC  CROP  P12 P12_c02.jpg scan_box=1067,1722,1316,1800 size=700x219
2026-12-03 15:17:16 UTC  CROP  P13 P13_c01.jpg scan_box=623,2075,839,2160 size=700x275
2026-12-03 15:17:16 UTC  CROP  P16 P16_c01.jpg scan_box=1489,2203,1575,2278 size=700x610
2026-12-03 15:18:13 UTC  READINGS  places=12 letters=20 seen_sha256=69a7663e24402577ae09aa3d6d819615b3607acc02ebe0f48cc4d14d89206642
2026-12-03 15:19:21 UTC  CROP  P12 P12_c03.jpg scan_box=724,1732,835,1799 size=700x423
2026-12-03 15:19:21 UTC  CROP  P13 P13_c02.jpg scan_box=1048,2078,1133,2122 size=700x362
2026-12-03 15:20:29 UTC  APPLY  places=12 changed=8 page_sha256=a6d99dc2f9052cf1a7a3eac93437d44424c155991a6691d054e5eb51236ca1aa answers_sha256=4193aa58e077e20aaff20774c5f81eb85ecbf60a461a5fbf1fa48b625e041e42 unknown_commands=0
2026-12-03 15:20:29 UTC  DONE  all conditions hold
```
