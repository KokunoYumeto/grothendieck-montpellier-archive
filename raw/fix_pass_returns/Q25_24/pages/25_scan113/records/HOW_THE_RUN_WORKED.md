# How the run worked: Q25_24_25_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_24_25_113

Page: cote 25, scan 113. Written by tools/done.py from out/progress.log, 2026-12-03 20:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:14:50 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=9
2026-12-03 20:14:59 UTC  CROP  P01 P01_c01.jpg scan_box=184,86,334,178 size=700x429
2026-12-03 20:14:59 UTC  CROP  P02 P02_c01.jpg scan_box=542,91,1114,237 size=700x179
2026-12-03 20:14:59 UTC  CROP  P03 P03_c01.jpg scan_box=492,442,978,520 size=700x112
2026-12-03 20:14:59 UTC  CROP  P03 P03_c02.jpg scan_box=1127,609,1481,712 size=700x204
2026-12-03 20:14:59 UTC  CROP  P03 P03_c03.jpg scan_box=1250,1165,1545,1273 size=700x256
2026-12-03 20:14:59 UTC  CROP  P11 P11_c01.jpg scan_box=99,1379,374,1467 size=700x224 on=page.jpg
2026-12-03 20:15:25 UTC  READINGS  places=4 letters=4 seen_sha256=c307bb0852dc23960e3eb7cdbfac5ddacfc40270f3a84b0b050d8c33fbbe0029
2026-12-03 20:15:32 UTC  CROP  X01 X01_c01.jpg scan_box=1216,1617,1511,1683 size=700x157 on=G03
2026-12-03 20:15:32 UTC  CROP  P08 P08_c01.jpg scan_box=191,1766,875,1839 size=700x75
2026-12-03 20:15:32 UTC  CROP  P10 P10_c01.jpg scan_box=303,89,487,223 size=700x510 on=G01
2026-12-03 20:15:53 UTC  CROP  X02 X02_c01.jpg scan_box=1055,1763,1287,1844 size=700x244 on=G04
2026-12-03 20:16:23 UTC  APPLY-STOPPED  rows P03 and P11 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:16:26 UTC  APPLY-STOPPED  rows P03 and P11 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:16:40 UTC  APPLY  places=4 changed=4 page_sha256=914044e59e209d3c0759c0c622f93a75f5d6d7743dfb3d9debc762f46a4504f7 answers_sha256=ec1647ce9febb32ef299a486fe6d6cbc6d4a24a2aaa21f37ac501b100dcd0d50 unknown_commands=0
2026-12-03 20:16:40 UTC  DONE  all conditions hold
2026-12-03 20:19:20 UTC  DONE  all conditions hold
```
