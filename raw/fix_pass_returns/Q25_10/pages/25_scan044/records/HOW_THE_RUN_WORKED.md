# How the run worked: Q25_10_25_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_10_25_044

Page: cote 25, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:05 UTC  PLACES  places=6 pictures=8 his=0 placed_by_map=25
2026-12-03 15:44:56 UTC  CROP  P01 P01_c01.jpg scan_box=1566,0,1681,91 size=700x554 on=page
2026-12-03 15:44:57 UTC  CROP  P18 P18_c01.jpg scan_box=911,1193,1315,1261 size=700x118
2026-12-03 15:44:57 UTC  CROP  P22 P22_c01.jpg scan_box=937,1345,1173,1405 size=700x178
2026-12-03 15:44:57 UTC  CROP  P23 P23_c01.jpg scan_box=1232,1691,1337,1778 size=700x580
2026-12-03 15:44:58 UTC  CROP  P25 P25_c01.jpg scan_box=967,1975,1050,2048 size=700x616
2026-12-03 15:44:58 UTC  CROP  P26 P26_c01.jpg scan_box=29,765,367,1001 size=700x489
2026-12-03 15:44:58 UTC  CROP  P26 P26_c02.jpg scan_box=29,961,329,1226 size=700x618
2026-12-03 15:44:58 UTC  CROP  X01 X01_c01.jpg scan_box=1353,1346,1651,1404 size=700x136 on=G05
2026-12-03 15:45:44 UTC  READINGS  places=6 letters=6 seen_sha256=7d4f234815d73ab1f180353808edc01e8e3d488892c2c5b3e6c96ef2c885742d
2026-12-03 15:46:35 UTC  CROP  X02 X02_c01.jpg scan_box=1296,1257,1391,1334 size=700x567 on=G05
2026-12-03 15:46:35 UTC  CROP  X03 X03_c01.jpg scan_box=1110,1401,1295,1475 size=700x280 on=G05
2026-12-03 15:49:58 UTC  APPLY  places=6 changed=8 page_sha256=fa6dd06bd1b45419d8511172934a8d888c8aba801685a98a45715b20c67172dc answers_sha256=630d2500a0776c49d86e698b1982de7d998dd04911ecd429e06095f58ed23802 unknown_commands=0
2026-12-03 15:49:58 UTC  DONE  all conditions hold
```
