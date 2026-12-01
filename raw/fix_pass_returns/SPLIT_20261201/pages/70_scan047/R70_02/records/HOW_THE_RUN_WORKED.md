# How the run worked: R70_02_70_047

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R70_02_70_047

Page: cote 70, scan 47. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:56:14 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-01 17:57:05 UTC  CROP  P01 P01_c01.jpg scan_box=928,64,1383,175 size=700x171
2026-12-01 17:57:05 UTC  CROP  P01 P01_c02.jpg scan_box=1313,21,1610,173 size=700x358
2026-12-01 17:57:05 UTC  CROP  P02 P02_c01.jpg scan_box=1142,169,1352,251 size=700x273
2026-12-01 17:57:06 UTC  CROP  P02 P02_c02.jpg scan_box=861,261,1449,393 size=700x157
2026-12-01 17:57:06 UTC  CROP  P03 P03_c01.jpg scan_box=239,384,365,486 size=700x567
2026-12-01 17:57:06 UTC  CROP  P04 P04_c01.jpg scan_box=458,374,995,505 size=700x171
2026-12-01 17:57:07 UTC  CROP  P04 P04_c02.jpg scan_box=1111,372,1666,505 size=700x168
2026-12-01 17:57:07 UTC  CROP  P05 P05_c01.jpg scan_box=813,556,1454,661 size=700x115
2026-12-01 17:57:07 UTC  CROP  P07 P07_c01.jpg scan_box=1357,1067,1665,1186 size=700x270
2026-12-01 17:57:07 UTC  CROP  P07 P07_c02.jpg scan_box=251,1327,693,1405 size=700x124
2026-12-01 17:57:08 UTC  CROP  P22 P22_c01.jpg scan_box=987,2095,1205,2158 size=700x202
2026-12-01 17:57:08 UTC  CROP  P24 P24_c01.jpg scan_box=1258,2263,1479,2341 size=700x247
2026-12-01 17:57:08 UTC  CROP  P22 P22_c02.jpg scan_box=216,1334,1690,1828 size=700x235 on=page.jpg
2026-12-01 17:57:09 UTC  CROP  P24 P24_c02.jpg scan_box=204,1799,1674,2165 size=700x174 on=page.jpg
2026-12-01 17:57:46 UTC  READINGS  places=8 letters=16 seen_sha256=1ddf7d0400d30ae8325ae4f8fe77927ca2227ae5142c9f3cfdb477e0e7c2b2de
2026-12-01 17:58:57 UTC  CROP  P22 P22_c03.jpg scan_box=1135,2091,1214,2152 size=700x541
2026-12-01 17:59:29 UTC  APPLY  places=8 changed=1 page_sha256=d072d7e08042a984d585af5be4f5284c6e68288066546f8c579e788a63ea8ed9 answers_sha256=5413d9f59669bd9569d27ff1449c14ecaa1dee59fb42d81f0518b33846cd2a2e unknown_commands=0
2026-12-01 17:59:30 UTC  DONE  all conditions hold
2026-12-01 18:05:35 UTC  DONE  all conditions hold
2026-12-01 18:06:23 UTC  DONE  all conditions hold
```
