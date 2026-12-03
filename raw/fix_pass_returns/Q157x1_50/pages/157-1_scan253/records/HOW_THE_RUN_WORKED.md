# How the run worked: Q157x1_50_157-1_253

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_50_157-1_253

Page: cote 157-1, scan 253. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 7 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:21 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=16
2026-12-03 15:52:29 UTC  CROP  P02 P02_c01.jpg scan_box=1325,41,1414,96 size=700x433
2026-12-03 15:52:30 UTC  CROP  P03 P03_c01.jpg scan_box=674,125,842,205 size=700x333
2026-12-03 15:52:30 UTC  CROP  P03 P03_c02.jpg scan_box=943,115,1198,252 size=700x376
2026-12-03 15:52:30 UTC  CROP  P03 P03_c03.jpg scan_box=981,229,1164,310 size=700x310
2026-12-03 15:52:31 UTC  CROP  P06 P06_c01.jpg scan_box=572,576,748,652 size=700x302
2026-12-03 15:52:31 UTC  CROP  P08 P08_c01.jpg scan_box=283,797,398,909 size=700x682
2026-12-03 15:52:31 UTC  CROP  P09 P09_c01.jpg scan_box=593,896,676,972 size=700x641
2026-12-03 15:52:31 UTC  CROP  P10 P10_c01.jpg scan_box=969,877,1088,966 size=700x524
2026-12-03 15:52:32 UTC  CROP  P14 P14_c01.jpg scan_box=844,1845,1089,2045 size=700x571
2026-12-03 15:52:32 UTC  CROP  P14 P14_c02.jpg scan_box=1102,1826,1404,1954 size=700x297
2026-12-03 15:52:32 UTC  CROP  P14 P14_c03.jpg scan_box=1421,1823,1670,1951 size=700x360
2026-12-03 15:52:32 UTC  CROP  X01 X01_c01.jpg scan_box=1017,1041,1177,1157 size=700x508 on=G04
2026-12-03 15:52:33 UTC  CROP  X02 X02_c01.jpg scan_box=789,1340,953,1420 size=700x341 on=G05
2026-12-03 15:53:36 UTC  READINGS  places=7 letters=7 seen_sha256=9791ebc31f409f6421d71a0f15e90cc8d4a5f8c59258b8fb681e1f488d6048fd
2026-12-03 15:54:44 UTC  APPLY  places=7 changed=9 page_sha256=25e97c222a681517b3156e006765134bf6ef7f4849489acc56d01796787016ac answers_sha256=dad637506cde08aafeed6b657d30bd74a161d75ed1bdfc29c3ae315a34b88793 unknown_commands=0
2026-12-03 15:54:44 UTC  DONE  all conditions hold
```
