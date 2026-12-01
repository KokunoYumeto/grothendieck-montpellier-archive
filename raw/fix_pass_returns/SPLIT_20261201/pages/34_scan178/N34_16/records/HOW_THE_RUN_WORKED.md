# How the run worked: N34_16_34_178

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_16_34_178

Page: cote 34, scan 178. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:50:02 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-01 17:50:24 UTC  CROP  P02 P02_c01.jpg scan_box=1007,42,1340,116 size=700x156
2026-12-01 17:50:24 UTC  CROP  P04 P04_c01.jpg scan_box=581,185,862,283 size=700x244
2026-12-01 17:50:25 UTC  CROP  P04 P04_c02.jpg scan_box=868,186,1231,287 size=700x195
2026-12-01 17:50:25 UTC  CROP  P06 P06_c01.jpg scan_box=921,269,1096,340 size=700x284
2026-12-01 17:50:25 UTC  CROP  P07 P07_c01.jpg scan_box=1265,278,1432,345 size=700x281
2026-12-01 17:50:25 UTC  CROP  P08 P08_c01.jpg scan_box=285,391,458,444 size=700x214
2026-12-01 17:50:26 UTC  CROP  P09 P09_c01.jpg scan_box=617,403,941,492 size=700x192
2026-12-01 17:50:26 UTC  CROP  P11 P11_c01.jpg scan_box=279,641,355,710 size=700x636
2026-12-01 17:50:27 UTC  CROP  P12 P12_c01.jpg scan_box=508,617,814,708 size=700x208
2026-12-01 17:50:27 UTC  CROP  P17 P17_c01.jpg scan_box=584,1517,701,1640 size=666x700
2026-12-01 17:50:28 UTC  CROP  P18 P18_c01.jpg scan_box=395,1629,505,1734 size=700x668
2026-12-01 17:50:28 UTC  CROP  P22 P22_c01.jpg scan_box=572,1786,877,1876 size=700x207
2026-12-01 17:50:29 UTC  CROP  P22 P22_c02.jpg scan_box=857,1781,1273,1874 size=700x156
2026-12-01 17:50:29 UTC  CROP  P25 P25_c01.jpg scan_box=1550,1940,1617,2018 size=601x700
2026-12-01 17:50:51 UTC  READINGS  places=12 letters=24 seen_sha256=5d616ae52cb76d5a9329c279535b4520eae50ba1d9a90656e6a7d4e736c8073c
2026-12-01 17:51:14 UTC  CROP  P02 P02_c02.jpg scan_box=1174,41,1347,127 size=700x348
2026-12-01 17:51:15 UTC  CROP  P17 P17_c02.jpg scan_box=583,1516,792,1631 size=700x385
2026-12-01 17:51:15 UTC  CROP  P09 P09_c02.jpg scan_box=1187,419,1425,509 size=700x265
2026-12-01 17:52:09 UTC  APPLY  places=12 changed=9 page_sha256=b5e2eec86893c5291ee638bcd33d59528a13f4043630d97af67fc4071959ebf0 answers_sha256=d89a42e1197eae280da6ec2ad0831bd8bd6b95a1777247e22c51197ef6154d8b unknown_commands=0
2026-12-01 17:52:09 UTC  DONE  all conditions hold
2026-12-01 18:26:20 UTC  DONE  all conditions hold
```
