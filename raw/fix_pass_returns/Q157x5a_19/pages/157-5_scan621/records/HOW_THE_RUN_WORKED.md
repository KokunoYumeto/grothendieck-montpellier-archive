# How the run worked: Q157x5a_19_157-5_621

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_19_157-5_621

Page: cote 157-5, scan 621. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:46 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=22
2026-12-03 15:54:51 UTC  CROP  P04 P04_c01.jpg scan_box=437,593,664,680 size=700x268
2026-12-03 15:54:51 UTC  CROP  P04 P04_c02.jpg scan_box=742,564,1090,714 size=700x302
2026-12-03 15:54:52 UTC  CROP  P04 P04_c03.jpg scan_box=1130,523,1475,664 size=700x286
2026-12-03 15:54:52 UTC  CROP  P06 P06_c01.jpg scan_box=413,851,517,921 size=700x471
2026-12-03 15:54:52 UTC  CROP  P07 P07_c01.jpg scan_box=209,1272,270,1357 size=502x700
2026-12-03 15:54:52 UTC  CROP  P08 P08_c01.jpg scan_box=317,1268,382,1354 size=529x700
2026-12-03 15:54:52 UTC  CROP  P09 P09_c01.jpg scan_box=535,1234,814,1335 size=700x253
2026-12-03 15:54:53 UTC  CROP  P10 P10_c01.jpg scan_box=803,1286,932,1413 size=700x689
2026-12-03 15:54:53 UTC  CROP  P17 P17_c01.jpg scan_box=1042,1831,1506,1956 size=700x189
2026-12-03 15:54:53 UTC  CROP  P19 P19_c01.jpg scan_box=813,1949,1522,2062 size=700x112
2026-12-03 15:54:53 UTC  CROP  P21 P21_c01.jpg scan_box=1379,2046,1529,2144 size=700x457
2026-12-03 15:54:53 UTC  CROP  P22 P22_c01.jpg scan_box=787,2176,894,2300 size=604x700
2026-12-03 15:54:54 UTC  CROP  X01 X01_c01.jpg scan_box=622,1529,734,1585 size=700x350 on=G03
2026-12-03 15:55:53 UTC  READINGS  places=10 letters=10 seen_sha256=aa78955d84f06d7eb62298995710fd75df29f4991896233ceca3e2b3ad322ef4
2026-12-03 15:56:55 UTC  CROP  X02 X02_c01.jpg scan_box=1366,254,1517,332 size=700x362 on=G01
2026-12-03 15:57:41 UTC  APPLY  places=10 changed=11 page_sha256=d06e895f60c46930e4c226a861d1c717a59191ab6a394e21b409a0258fe3dd1d answers_sha256=49b998b6d686722f37e832b3d6657249521dfde650e0438bd0259d1e2609c865 unknown_commands=0
2026-12-03 15:57:41 UTC  DONE  all conditions hold
```
