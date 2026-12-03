# How the run worked: Q157x1_31_157-1_160

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_31_157-1_160

Page: cote 157-1, scan 160. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:36 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=18
2026-12-03 15:43:05 UTC  CROP  P01 P01_c01.jpg scan_box=441,67,1129,160 size=700x95
2026-12-03 15:43:06 UTC  CROP  P02 P02_c01.jpg scan_box=1333,185,1575,255 size=700x202
2026-12-03 15:43:07 UTC  CROP  P02 P02_c02.jpg scan_box=614,197,1190,313 size=700x141
2026-12-03 15:43:07 UTC  CROP  P05 P05_c01.jpg scan_box=519,577,661,659 size=700x404
2026-12-03 15:43:08 UTC  CROP  P10 P10_c01.jpg scan_box=908,1353,1377,1461 size=700x161
2026-12-03 15:43:09 UTC  CROP  P12 P12_c01.jpg scan_box=310,1606,946,1701 size=700x105 on=G05
2026-12-03 15:43:09 UTC  CROP  P13 P13_c01.jpg scan_box=651,1647,1069,1739 size=700x154 on=G05
2026-12-03 15:43:10 UTC  CROP  P14 P14_c01.jpg scan_box=1096,1604,1520,1691 size=700x144
2026-12-03 15:43:11 UTC  CROP  P18 P18_c01.jpg scan_box=1152,2114,1535,2222 size=700x197
2026-12-03 15:43:11 UTC  CROP  P19 P19_c01.jpg scan_box=1389,219,1648,392 size=700x468 on=G01
2026-12-03 15:43:12 UTC  CROP  P20 P20_c01.jpg scan_box=19,282,431,666 size=700x652 on=G01
2026-12-03 15:44:44 UTC  READINGS  places=10 letters=10 seen_sha256=07910a84bfc24f93869a40335da83913a1de0d6d754528885b2a47b2978413ba
2026-12-03 15:47:16 UTC  CROP  P19 P19_c02.jpg scan_box=1447,261,1669,389 size=700x404 on=G01
2026-12-03 15:47:16 UTC  CROP  X01 X01_c01.jpg scan_box=185,1649,309,1781 size=658x700 on=G04
2026-12-03 15:47:17 UTC  CROP  X02 X02_c01.jpg scan_box=682,1842,809,1931 size=700x491 on=G05
2026-12-03 15:47:17 UTC  CROP  X03 X03_c01.jpg scan_box=227,1244,553,1361 size=700x251 on=G04
2026-12-03 15:51:19 UTC  APPLY  places=10 changed=11 page_sha256=64b7fa387dcd82eb9ee59e6f655814cab651cddde7a7a1d549270dc5715b7b52 answers_sha256=699f7af7792e683c8c2ba2bc58098f4fd9ef6620a01e87459f91802e3b94a94a unknown_commands=0
2026-12-03 15:51:19 UTC  DONE  all conditions hold
2026-12-03 15:52:13 UTC  APPLY  places=10 changed=11 page_sha256=64b7fa387dcd82eb9ee59e6f655814cab651cddde7a7a1d549270dc5715b7b52 answers_sha256=6d65e6e090bd90a78a13cf22e68e041f890ef3dadf071b388f13c5bb20cb1af7 unknown_commands=0
2026-12-03 15:52:13 UTC  DONE  all conditions hold
2026-12-03 15:54:36 UTC  DONE  all conditions hold
```
