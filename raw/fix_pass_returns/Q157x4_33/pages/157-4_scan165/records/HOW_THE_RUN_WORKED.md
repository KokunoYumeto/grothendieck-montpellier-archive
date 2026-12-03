# How the run worked: Q157x4_33_157-4_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_33_157-4_165

Page: cote 157-4, scan 165. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:14 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=18
2026-12-03 15:33:51 UTC  CROP  P01 P01_c01.jpg scan_box=706,22,787,92 size=700x605
2026-12-03 15:33:51 UTC  CROP  P02 P02_c01.jpg scan_box=529,60,707,126 size=700x260
2026-12-03 15:33:51 UTC  CROP  P03 P03_c01.jpg scan_box=831,95,984,166 size=700x325
2026-12-03 15:33:52 UTC  CROP  P04 P04_c01.jpg scan_box=1145,82,1222,161 size=682x700
2026-12-03 15:33:52 UTC  CROP  P05 P05_c01.jpg scan_box=1218,92,1436,161 size=700x222
2026-12-03 15:33:52 UTC  CROP  P07 P07_c01.jpg scan_box=1353,177,1541,261 size=700x313
2026-12-03 15:33:52 UTC  CROP  P10 P10_c01.jpg scan_box=727,1091,853,1169 size=700x433
2026-12-03 15:33:53 UTC  CROP  P12 P12_c01.jpg scan_box=450,1185,859,1266 size=700x139
2026-12-03 15:33:53 UTC  CROP  P14 P14_c01.jpg scan_box=802,1213,1269,1310 size=700x145
2026-12-03 15:33:53 UTC  CROP  P17 P17_c01.jpg scan_box=337,2023,456,2130 size=700x629
2026-12-03 15:33:53 UTC  CROP  P17 P17_c02.jpg scan_box=754,1992,1084,2128 size=700x288
2026-12-03 15:35:38 UTC  READINGS  places=10 letters=10 seen_sha256=ffd8259cd50ca5ae5387abd312f96e4c0669aa02a63c0200198836e531898317
2026-12-03 15:36:40 UTC  APPLY  places=10 changed=7 page_sha256=8d84b8e57f70395b10e93ed951d2f7103b03a4b0ca057ce4129c0512804d71f5 answers_sha256=1ecd88e399be4e0c70569af3d1e58026562ea3bdde38a9df10a9bdb83cf4389a unknown_commands=0
2026-12-03 15:36:41 UTC  DONE  all conditions hold
2026-12-03 16:03:01 UTC  DONE  all conditions hold
```
