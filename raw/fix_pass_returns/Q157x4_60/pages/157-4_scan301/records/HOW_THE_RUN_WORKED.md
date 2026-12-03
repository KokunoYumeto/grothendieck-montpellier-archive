# How the run worked: Q157x4_60_157-4_301

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_60_157-4_301

Page: cote 157-4, scan 301. Written by tools/done.py from out/progress.log, 2026-12-03 17:14:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:09:23 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=15
2026-12-03 17:10:32 UTC  CROP  P01 P01_c01.jpg scan_box=629,17,735,94 size=700x508
2026-12-03 17:10:33 UTC  CROP  P02 P02_c01.jpg scan_box=1029,62,1431,151 size=700x155
2026-12-03 17:10:33 UTC  CROP  P03 P03_c01.jpg scan_box=413,136,661,212 size=700x215
2026-12-03 17:10:33 UTC  CROP  P03 P03_c02.jpg scan_box=831,160,1121,250 size=700x217
2026-12-03 17:10:33 UTC  CROP  P04 P04_c01.jpg scan_box=1108,254,1357,330 size=700x214
2026-12-03 17:10:33 UTC  CROP  P04 P04_c02.jpg scan_box=618,393,906,469 size=700x185
2026-12-03 17:10:34 UTC  CROP  P05 P05_c01.jpg scan_box=694,515,1303,657 size=700x163
2026-12-03 17:10:34 UTC  CROP  P06 P06_c01.jpg scan_box=532,747,725,851 size=700x377
2026-12-03 17:10:34 UTC  CROP  P07 P07_c01.jpg scan_box=1436,607,1661,908 size=523x700
2026-12-03 17:10:34 UTC  CROP  P12 P12_c01.jpg scan_box=684,1531,1072,1631 size=700x180
2026-12-03 17:10:34 UTC  CROP  P15 P15_c01.jpg scan_box=652,2234,885,2326 size=700x276
2026-12-03 17:11:59 UTC  READINGS  places=9 letters=9 seen_sha256=1f465c5f58db379598f93ce9221c97b33e725aa31a052d255027ca33f0cf6594
2026-12-03 17:13:38 UTC  CROP  X01 X01_c01.jpg scan_box=1118,1826,1601,1955 size=700x187 on=G03
2026-12-03 17:14:34 UTC  APPLY  places=9 changed=7 page_sha256=356798fdcacbd212d773882b1a1577ff1d3e047be80dfe864b02970d47ec212d answers_sha256=e33e609ed688e0684451c742d51da54124b53a5798a2ecad338e8ffe561d3214 unknown_commands=0
2026-12-03 17:14:34 UTC  DONE  all conditions hold
```
