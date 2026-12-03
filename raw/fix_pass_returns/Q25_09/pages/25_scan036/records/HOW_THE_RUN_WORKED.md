# How the run worked: Q25_09_25_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_09_25_036

Page: cote 25, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:48 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=42
2026-12-03 20:13:08 UTC  CROP  P01 P01_c01.jpg scan_box=644,83,788,146 size=700x306
2026-12-03 20:13:09 UTC  CROP  P06 P06_c01.jpg scan_box=230,229,535,291 size=700x142
2026-12-03 20:13:09 UTC  CROP  P11 P11_c01.jpg scan_box=905,286,1525,362 size=700x86
2026-12-03 20:13:09 UTC  CROP  P12 P12_c01.jpg scan_box=231,368,507,445 size=700x195
2026-12-03 20:13:09 UTC  CROP  P23 P23_c01.jpg scan_box=1306,632,1517,723 size=700x302
2026-12-03 20:13:09 UTC  CROP  P29 P29_c01.jpg scan_box=253,1641,864,1731 size=700x103
2026-12-03 20:13:09 UTC  CROP  P30 P30_c01.jpg scan_box=1337,1631,1685,1730 size=700x199
2026-12-03 20:13:09 UTC  CROP  P36 P36_c01.jpg scan_box=1152,1734,1380,1832 size=700x301
2026-12-03 20:13:09 UTC  CROP  P38 P38_c01.jpg scan_box=1140,1849,1380,1948 size=700x289
2026-12-03 20:13:09 UTC  CROP  P44 P44_c01.jpg scan_box=34,1429,362,1681 size=700x538 on=page.jpg
2026-12-03 20:13:09 UTC  CROP  P29 P29_c02.jpg scan_box=857,1639,1367,1695 size=700x77
2026-12-03 20:13:09 UTC  CROP  P30 P30_c02.jpg scan_box=1563,1643,1685,1742 size=700x568 on=page.jpg
2026-12-03 20:13:30 UTC  READINGS  places=10 letters=10 seen_sha256=7912d9939ae655ef0e0a8ef7a212a4a5ce8570589a061b0c901d9aa9de992c00
2026-12-03 20:13:45 UTC  CROP  X01 X01_c01.jpg scan_box=473,371,718,439 size=700x194 on=G01
2026-12-03 20:13:45 UTC  CROP  X02 X02_c01.jpg scan_box=57,880,156,953 size=700x516 on=page.jpg
2026-12-03 20:14:20 UTC  APPLY  places=10 changed=9 page_sha256=d02ecf33f7d69a268f7f2687de6e077aa32d16a0d4705eea4f17d88ee24bbbfd answers_sha256=92a4afe528e697899a0adb48b24c62ee072397704298fb476dcc81471d9bcdca unknown_commands=0
2026-12-03 20:14:20 UTC  DONE  all conditions hold
2026-12-03 20:18:43 UTC  DONE  all conditions hold
```
