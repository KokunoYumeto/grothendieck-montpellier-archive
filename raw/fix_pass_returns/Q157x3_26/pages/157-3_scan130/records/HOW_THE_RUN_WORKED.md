# How the run worked: Q157x3_26_157-3_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_26_157-3_130

Page: cote 157-3, scan 130. Written by tools/done.py from out/progress.log, 2026-12-03 18:43:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:26:41 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=18
2026-12-03 18:27:45 UTC  CROP  P01 P01_c01.jpg scan_box=1065,77,1299,142 size=700x194
2026-12-03 18:27:45 UTC  CROP  P02 P02_c01.jpg scan_box=1234,299,1556,377 size=700x170
2026-12-03 18:27:45 UTC  CROP  P05 P05_c01.jpg scan_box=1102,670,1667,755 size=700x105
2026-12-03 18:27:45 UTC  CROP  P05 P05_c02.jpg scan_box=243,848,640,949 size=700x178
2026-12-03 18:27:45 UTC  CROP  P06 P06_c01.jpg scan_box=821,776,1094,891 size=700x295
2026-12-03 18:27:46 UTC  CROP  P08 P08_c01.jpg scan_box=401,1098,591,1195 size=700x357 on=G03
2026-12-03 18:27:46 UTC  CROP  P16 P16_c01.jpg scan_box=918,1976,976,2029 size=700x640
2026-12-03 18:27:46 UTC  CROP  P16 P16_c02.jpg scan_box=1123,1964,1392,2035 size=700x185
2026-12-03 18:29:02 UTC  CROP  P06 P06_c02.jpg scan_box=1464,737,1578,789 size=700x319
2026-12-03 18:29:02 UTC  CROP  X01 X01_c01.jpg scan_box=991,1241,1134,1330 size=700x436 on=G03
2026-12-03 18:29:56 UTC  READINGS  places=6 letters=6 seen_sha256=27a660ae9c5fd9362464f4f79a8d262360b0e3ec7e5eb4b15e5078bcb5b18155
2026-12-03 18:32:25 UTC  CROP  X02 X02_c01.jpg scan_box=1193,595,1598,721 size=700x218 on=G02
2026-12-03 18:32:54 UTC  CROP  X03 X03_c01.jpg scan_box=404,1365,674,1483 size=700x306 on=G03
2026-12-03 18:34:18 UTC  APPLY  places=6 changed=9 page_sha256=812b66942c3a607e297ce0b121f6a5efae41722ff652946614ad6be1db43076d answers_sha256=d0fd81a95f22994df2d8dfff14eca772ca6960426be1e5046a59b67fe0fb5510 unknown_commands=0
2026-12-03 18:34:18 UTC  DONE  all conditions hold
2026-12-03 18:43:58 UTC  DONE  all conditions hold
```
