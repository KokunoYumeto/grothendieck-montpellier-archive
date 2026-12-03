# How the run worked: Q157x1_29_157-1_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_29_157-1_146

Page: cote 157-1, scan 146. Written by tools/done.py from out/progress.log, 2026-12-03 16:20:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:15:26 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=27
2026-12-03 16:16:17 UTC  CROP  P01 P01_c01.jpg scan_box=432,65,523,140 size=700x577
2026-12-03 16:16:17 UTC  CROP  P02 P02_c01.jpg scan_box=571,70,689,139 size=700x409
2026-12-03 16:16:18 UTC  CROP  P03 P03_c01.jpg scan_box=579,139,922,297 size=700x322
2026-12-03 16:16:18 UTC  CROP  P04 P04_c01.jpg scan_box=265,296,368,378 size=700x557
2026-12-03 16:16:18 UTC  CROP  P06 P06_c01.jpg scan_box=1240,259,1445,389 size=700x444
2026-12-03 16:16:18 UTC  CROP  P08 P08_c01.jpg scan_box=1030,687,1350,856 size=700x370
2026-12-03 16:16:18 UTC  CROP  P12 P12_c01.jpg scan_box=972,906,1629,1001 size=700x101
2026-12-03 16:16:18 UTC  CROP  P14 P14_c01.jpg scan_box=558,1262,706,1329 size=700x317
2026-12-03 16:16:19 UTC  CROP  P20 P20_c01.jpg scan_box=540,1608,688,1688 size=700x378
2026-12-03 16:16:19 UTC  CROP  P27 P27_c01.jpg scan_box=1474,2266,1596,2341 size=700x430
2026-12-03 16:17:21 UTC  READINGS  places=10 letters=10 seen_sha256=bbca8a7bb2bc1dec0a7ea3fbbcb9fd21c57ffd075ce7e6e96c6faf01acb7cde2
2026-12-03 16:17:49 UTC  CROP  P08 P08_c02.jpg scan_box=287,808,384,893 size=700x613
2026-12-03 16:17:49 UTC  CROP  P12 P12_c02.jpg scan_box=1391,719,1655,803 size=700x223
2026-12-03 16:19:06 UTC  CROP  X01 X01_c01.jpg scan_box=289,1529,543,1626 size=700x267 on=G04
2026-12-03 16:19:06 UTC  CROP  X02 X02_c01.jpg scan_box=629,1818,870,1899 size=700x235 on=G05
2026-12-03 16:20:36 UTC  APPLY  places=10 changed=6 page_sha256=bb8bdeea37929b817cf3c48560b5d2d7fad1b249ca03b572af01e4089f47b8a3 answers_sha256=4d56e80d813fea0aea4344f4a1c502abeccd3dc31aa82567784ebb4d9a019448 unknown_commands=0
2026-12-03 16:20:37 UTC  DONE  all conditions hold
```
