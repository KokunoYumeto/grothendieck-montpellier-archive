# How the run worked: Q156x3s_03_156-3_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_03_156-3_034

Page: cote 156-3, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 16:04:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:59:11 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=13
2026-12-02 16:00:19 UTC  CROP  P01 P01_c01.jpg scan_box=267,128,375,223 size=700x616
2026-12-02 16:00:19 UTC  CROP  P03 P03_c01.jpg scan_box=314,243,379,340 size=469x700
2026-12-02 16:00:19 UTC  CROP  P06 P06_c01.jpg scan_box=349,398,794,497 size=700x156
2026-12-02 16:00:19 UTC  CROP  P08 P08_c01.jpg scan_box=796,454,993,561 size=700x380
2026-12-02 16:00:19 UTC  CROP  P09 P09_c01.jpg scan_box=1302,472,1437,541 size=700x358
2026-12-02 16:00:20 UTC  CROP  P10 P10_c01.jpg scan_box=791,725,1469,870 size=700x150
2026-12-02 16:00:20 UTC  CROP  P11 P11_c01.jpg scan_box=307,1273,760,1440 size=700x258
2026-12-02 16:00:20 UTC  CROP  P11 P11_c02.jpg scan_box=1014,1245,1596,1330 size=700x102
2026-12-02 16:00:20 UTC  CROP  P13 P13_c01.jpg scan_box=1250,2116,1605,2200 size=700x166
2026-12-02 16:00:20 UTC  CROP  P14 P14_c01.jpg scan_box=7,311,396,822 size=533x700 on=G02
2026-12-02 16:00:20 UTC  CROP  X01 X01_c01.jpg scan_box=850,537,1167,626 size=700x197 on=G02
2026-12-02 16:01:52 UTC  READINGS  places=9 letters=11 seen_sha256=81079f5b2e6530005855ea712c954b58c946e9a23258ee74a7e1f2ceccd4c5dc
2026-12-02 16:04:05 UTC  APPLY  places=9 changed=6 page_sha256=1155cba81418d9eb24766c759e736f7ef2663298cba39d36205c86bb8d5cdc05 answers_sha256=28ea4f45f2c7a7dfcafb3ff95f62bbf162a678e5e62f10d2e96100c2f4e69042 unknown_commands=0
2026-12-02 16:04:05 UTC  DONE  all conditions hold
```
