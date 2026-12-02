# How the run worked: Q136sm_09_142_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q136sm_09_142_118

Page: cote 142, scan 118. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:03:00 UTC  PLACES  places=7 pictures=7 his=0 placed_by_map=8
2026-12-02 16:04:43 UTC  CROP  X01 X01_c01.jpg scan_box=462,916,821,1076 size=700x312 on=page.jpg
2026-12-02 16:04:43 UTC  CROP  P07 P07_c01.jpg scan_box=574,1111,791,1326 size=700x694 on=G03
2026-12-02 16:04:43 UTC  CROP  P08 P08_c01.jpg scan_box=965,1163,1180,1251 size=700x287
2026-12-02 16:04:43 UTC  CROP  P12 P12_c01.jpg scan_box=870,1632,1466,1791 size=700x187 on=G04
2026-12-02 16:04:43 UTC  CROP  P14 P14_c01.jpg scan_box=1140,1545,1428,1624 size=700x192
2026-12-02 16:04:44 UTC  CROP  P25 P25_c01.jpg scan_box=1197,1922,1373,1999 size=700x306 on=G05
2026-12-02 16:04:44 UTC  CROP  P28 P28_c01.jpg scan_box=247,1494,829,1973 size=700x576 on=page.jpg
2026-12-02 16:04:44 UTC  CROP  P29 P29_c01.jpg scan_box=444,2041,812,2242 size=700x382
2026-12-02 16:04:44 UTC  CROP  P29 P29_c02.jpg scan_box=790,2041,1099,2233 size=700x435
2026-12-02 16:24:17 UTC  CROP  X01 X01_c02.jpg scan_box=306,940,466,1068 size=700x560 on=page.jpg
2026-12-02 16:25:14 UTC  READINGS  places=7 letters=7 seen_sha256=6c57d79ce10821e2ab35b57fbaca00acbf1bbb1c1a1d01e0871c2d22e8c01d8e
2026-12-02 16:27:51 UTC  APPLY  places=7 changed=2 page_sha256=95ff493b31168f082c68f6ca451a77085bece5ec1f5d11b5439bb1ae83542f5f answers_sha256=4e2682a03fbab605650fb11772897ba0e8fabd3984eb75e7ff8e4c2a8d9e59ee unknown_commands=0
2026-12-02 16:27:52 UTC  DONE  all conditions hold
2026-12-02 16:34:45 UTC  DONE  all conditions hold
2026-12-02 16:35:09 UTC  DONE  all conditions hold
```
