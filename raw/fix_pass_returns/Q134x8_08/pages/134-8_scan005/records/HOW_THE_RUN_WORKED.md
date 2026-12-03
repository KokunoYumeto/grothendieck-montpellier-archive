# How the run worked: Q134x8_08_134-8_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x8_08_134-8_005

Page: cote 134-8, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 19:14:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |

| decided by | places |
|---|---|
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:05:48 UTC  PLACES  places=4 pictures=10 his=0 placed_by_map=21
2026-12-03 19:07:11 UTC  CROP  P01 P01_c01.jpg scan_box=462,221,674,307 size=700x284
2026-12-03 19:07:12 UTC  CROP  P03 P03_c01.jpg scan_box=773,461,837,527 size=679x700
2026-12-03 19:07:13 UTC  CROP  P03 P03_c02.jpg scan_box=970,474,1029,532 size=700x688
2026-12-03 19:07:14 UTC  CROP  P10 P10_c01.jpg scan_box=743,1016,897,1100 size=700x382
2026-12-03 19:07:14 UTC  CROP  P10 P10_c02.jpg scan_box=912,1028,1081,1089 size=700x253
2026-12-03 19:07:15 UTC  CROP  P22 P22_c01.jpg scan_box=1254,197,1341,317 size=508x700 on=G01
2026-12-03 19:08:11 UTC  READINGS  places=4 letters=4 seen_sha256=e8ef85232f09978db561da84d33f3ba43e19a28294b51b7f93db7bf5287e689f
2026-12-03 19:10:10 UTC  CROP  X01 X01_c01.jpg scan_box=406,1777,483,1836 size=700x536 on=G08
2026-12-03 19:10:11 UTC  CROP  X02 X02_c01.jpg scan_box=820,1576,975,1661 size=700x384 on=G08
2026-12-03 19:12:29 UTC  APPLY-STOPPED  rows P01 and P22 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:13:05 UTC  APPLY-STOPPED  rows P01 and P22 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:13:37 UTC  APPLY  places=4 changed=4 page_sha256=648bee770b930711c5fb96f7ed627ca2f00709b34ce4a57dde40af0398a608d0 answers_sha256=708493dad858f02f23a2d24c94c061285f1cc31ca8dc0ca24ff972081ea8e04e unknown_commands=0
2026-12-03 19:13:38 UTC  DONE  all conditions hold
2026-12-03 19:14:11 UTC  DONE  all conditions hold
```
