# How the run worked: Q157x1_11_157-1_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_11_157-1_055

Page: cote 157-1, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:49 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=20
2026-12-03 15:33:12 UTC  CROP  P01 P01_c01.jpg scan_box=178,66,259,143 size=700x665
2026-12-03 15:33:12 UTC  CROP  P02 P02_c01.jpg scan_box=505,70,593,137 size=700x533
2026-12-03 15:33:12 UTC  CROP  P04 P04_c01.jpg scan_box=140,332,275,434 size=700x529
2026-12-03 15:33:13 UTC  CROP  P08 P08_c01.jpg scan_box=164,748,636,880 size=700x196
2026-12-03 15:33:13 UTC  CROP  P13 P13_c01.jpg scan_box=614,1290,1018,1389 size=700x172
2026-12-03 15:33:13 UTC  CROP  P13 P13_c02.jpg scan_box=1248,1271,1637,1385 size=700x205
2026-12-03 15:33:14 UTC  CROP  P15 P15_c01.jpg scan_box=637,1608,766,1684 size=700x412
2026-12-03 15:33:14 UTC  CROP  P15 P15_c02.jpg scan_box=943,1663,1044,1736 size=700x506
2026-12-03 15:33:14 UTC  CROP  P15 P15_c03.jpg scan_box=1127,1580,1281,1727 size=700x668
2026-12-03 15:33:14 UTC  CROP  P18 P18_c01.jpg scan_box=632,2152,809,2239 size=700x344
2026-12-03 15:33:15 UTC  CROP  P18 P18_c02.jpg scan_box=1209,2121,1662,2219 size=700x151
2026-12-03 15:33:15 UTC  CROP  P19 P19_c01.jpg scan_box=304,2261,425,2327 size=700x382
2026-12-03 15:34:22 UTC  READINGS  places=8 letters=8 seen_sha256=0404109f02464560296b9fd0d915e207901325085d2fe95a0f2e558ae43941d3
2026-12-03 15:35:10 UTC  CROP  X01 X01_c01.jpg scan_box=984,1994,1186,2053 size=700x204 on=G06
2026-12-03 15:35:10 UTC  CROP  P21 P21_c01.jpg scan_box=1130,1363,1648,1514 size=700x204 on=G04
2026-12-03 15:36:39 UTC  APPLY  places=8 changed=5 page_sha256=fde5d45d4beadb972628e8d7f6359d8aac713dcfb946ee907f38a9ba4f477480 answers_sha256=dff09dae7d9d477a14ab759d584f327b62e661f64ba48bcc228cd83809b75722 unknown_commands=0
2026-12-03 15:36:39 UTC  DONE  all conditions hold
2026-12-03 15:53:48 UTC  DONE  all conditions hold
```
