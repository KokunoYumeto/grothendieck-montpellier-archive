# How the run worked: FIXA38_79_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA38_79_091

Page: cote 79, scan 91. Written by tools/done.py from out/progress.log, 2026-12-01 15:42:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 2 |

| decided by | places |
|---|---|
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:33:18 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=3
2026-12-01 15:33:43 UTC  CROP  P01 P01_c01.jpg scan_box=550,446,842,593 size=700x352
2026-12-01 15:33:44 UTC  CROP  P01 P01_c02.jpg scan_box=1074,460,1635,599 size=700x173
2026-12-01 15:33:45 UTC  CROP  P01 P01_c03.jpg scan_box=1101,89,1670,452 size=700x447
2026-12-01 15:33:47 UTC  CROP  P02 P02_c01.jpg scan_box=444,1017,1135,1157 size=700x142
2026-12-01 15:33:47 UTC  CROP  P02 P02_c02.jpg scan_box=1212,648,1682,1069 size=700x627
2026-12-01 15:33:48 UTC  CROP  P02 P02_c03.jpg scan_box=413,1715,1170,1875 size=700x148
2026-12-01 15:33:48 UTC  CROP  P02 P02_c04.jpg scan_box=1092,1208,1682,1809 size=687x700
2026-12-01 15:33:49 UTC  CROP  P03 P03_c01.jpg scan_box=1209,2196,1323,2276 size=700x491
2026-12-01 15:34:05 UTC  CROP  P01 P01_c04.jpg scan_box=1200,463,1523,568 size=700x228
2026-12-01 15:34:52 UTC  READINGS  places=3 letters=6 seen_sha256=661493ae4125c4a66cafab96fcfdcac7d702a458113c15b717a0e44f03be03ed
2026-12-01 15:36:01 UTC  APPLY  places=3 changed=2 page_sha256=ebb2badb25af7a20eba1dbe4a8ed4cac8c8fa77e2566ee95e4228c31a6975618 answers_sha256=4e49cdf4f658c3da3186e7b61799284f856c28608e3365d8c08b8f399679816e unknown_commands=0
2026-12-01 15:36:03 UTC  DONE  all conditions hold
2026-12-01 15:42:16 UTC  DONE  all conditions hold
```
