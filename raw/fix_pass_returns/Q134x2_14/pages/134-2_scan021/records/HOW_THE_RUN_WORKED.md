# How the run worked: Q134x2_14_134-2_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_14_134-2_021

Page: cote 134-2, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:19:33 UTC  PLACES  places=5 pictures=7 his=0 placed_by_map=22
2026-12-03 08:20:19 UTC  CROP  P04 P04_c01.jpg scan_box=1019,763,1164,816 size=700x256
2026-12-03 08:20:19 UTC  CROP  P18 P18_c01.jpg scan_box=1468,1710,1673,1761 size=700x174
2026-12-03 08:20:19 UTC  CROP  P19 P19_c01.jpg scan_box=1439,1726,1552,1800 size=700x458
2026-12-03 08:20:19 UTC  CROP  P20 P20_c01.jpg scan_box=1522,1869,1647,1925 size=700x314
2026-12-03 08:20:20 UTC  CROP  P23 P23_c01.jpg scan_box=28,27,104,108 size=657x700 on=page.jpg
2026-12-03 08:20:20 UTC  CROP  P03 P03_c01.jpg scan_box=1045,704,1181,765 size=700x314
2026-12-03 08:20:20 UTC  CROP  P05 P05_c01.jpg scan_box=308,822,584,880 size=700x147 on=G02
2026-12-03 08:21:08 UTC  READINGS  places=5 letters=5 seen_sha256=539ae24aed68b7074436d5efc6528f8a41dbd464ccc1d988e20eba1adbdccb9c
2026-12-03 08:21:51 UTC  CROP  X01 X01_c01.jpg scan_box=340,1593,420,1672 size=700x691 on=G05
2026-12-03 08:23:22 UTC  CROP  X02 X02_c01.jpg scan_box=1045,1395,1170,1454 size=700x330 on=G04
2026-12-03 08:24:43 UTC  APPLY  places=5 changed=5 page_sha256=32fc0bb7e2d823f147194f6cb070a5b51586485edc712cbcc472df5cb9afd08e answers_sha256=34a3b4af9a1d600288ae36e264a41369e0ebdcd4df55345cd3d1b49df30a10d2 unknown_commands=0
2026-12-03 08:24:43 UTC  DONE  all conditions hold
2026-12-03 08:25:01 UTC  DONE  all conditions hold
```
