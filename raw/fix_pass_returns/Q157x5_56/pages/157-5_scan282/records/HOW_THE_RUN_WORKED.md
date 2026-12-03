# How the run worked: Q157x5_56_157-5_282

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_56_157-5_282

Page: cote 157-5, scan 282. Written by tools/done.py from out/progress.log, 2026-12-03 15:42:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P07 (none (G02 x0.62)).

## The log

```
2026-12-03 15:36:41 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=15
2026-12-03 15:38:39 UTC  CROP  P01 P01_c01.jpg scan_box=1372,86,1614,188 size=700x295
2026-12-03 15:38:40 UTC  CROP  P02 P02_c01.jpg scan_box=850,191,1009,288 size=700x427
2026-12-03 15:38:40 UTC  CROP  P06 P06_c01.jpg scan_box=231,724,781,921 size=700x251
2026-12-03 15:38:40 UTC  CROP  P06 P06_c02.jpg scan_box=255,1053,695,1234 size=700x288
2026-12-03 15:38:41 UTC  CROP  P08 P08_c01.jpg scan_box=1143,1087,1278,1206 size=700x617
2026-12-03 15:38:41 UTC  CROP  P09 P09_c01.jpg scan_box=1438,1076,1653,1217 size=700x459
2026-12-03 15:38:41 UTC  CROP  P10 P10_c01.jpg scan_box=1278,1197,1547,1302 size=700x273
2026-12-03 15:38:42 UTC  CROP  P15 P15_c01.jpg scan_box=1191,1724,1545,1883 size=700x314
2026-12-03 15:38:42 UTC  CROP  P15 P15_c02.jpg scan_box=778,1876,1324,2015 size=700x178
2026-12-03 15:38:42 UTC  CROP  P15 P15_c03.jpg scan_box=750,2136,1106,2239 size=700x203
2026-12-03 15:40:14 UTC  READINGS  places=8 letters=8 seen_sha256=d58a37fcdc8858025d5b46e74ff0f60b17f678a01568823aec37d5ee027464dc
2026-12-03 15:42:52 UTC  APPLY  places=8 changed=7 page_sha256=b5f7acdc2253987f6da2e2a8660a78283b3a23f61aecff76d94109f190c51cb9 answers_sha256=34b5ff62872fb7c6308f4c8e14a5400463ca40c920a300ef5fc5c80f18a4e4f3 unknown_commands=0
2026-12-03 15:42:52 UTC  DONE  all conditions hold
```
