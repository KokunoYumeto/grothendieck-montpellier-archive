# How the run worked: Q157x5_06_157-5_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_06_157-5_029

Page: cote 157-5, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 17:03:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:57:33 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=19
2026-12-03 16:58:08 UTC  CROP  P04 P04_c01.jpg scan_box=615,704,803,944 size=548x700
2026-12-03 16:58:08 UTC  CROP  P04 P04_c02.jpg scan_box=914,770,1179,959 size=700x499
2026-12-03 16:58:08 UTC  CROP  P04 P04_c03.jpg scan_box=870,933,1164,1137 size=700x486
2026-12-03 16:58:09 UTC  CROP  P05 P05_c01.jpg scan_box=278,1192,417,1276 size=700x423 on=G03
2026-12-03 16:58:09 UTC  CROP  P06 P06_c01.jpg scan_box=1335,1085,1551,1205 size=700x389
2026-12-03 16:58:09 UTC  CROP  P10 P10_c01.jpg scan_box=1356,1398,1639,1504 size=700x262
2026-12-03 16:58:09 UTC  CROP  P11 P11_c01.jpg scan_box=413,1575,547,1678 size=700x538
2026-12-03 16:58:10 UTC  CROP  P14 P14_c01.jpg scan_box=1260,1576,1575,1711 size=700x300
2026-12-03 16:58:10 UTC  CROP  P17 P17_c01.jpg scan_box=1109,2164,1373,2256 size=700x244
2026-12-03 16:58:10 UTC  CROP  P18 P18_c01.jpg scan_box=1026,2224,1132,2339 size=645x700
2026-12-03 16:58:10 UTC  CROP  P19 P19_c01.jpg scan_box=1386,2200,1639,2323 size=700x340
2026-12-03 16:59:12 UTC  CROP  P20 P20_c01.jpg scan_box=1275,539,1659,999 size=584x700 on=page.jpg
2026-12-03 16:59:12 UTC  CROP  P04 P04_c04.jpg scan_box=642,826,871,1105 size=575x700
2026-12-03 17:00:42 UTC  READINGS  places=10 letters=10 seen_sha256=87cbb23992c2707c3592ef5e71e4d6a927b873e6366f6ca7adcc361c3953fed3
2026-12-03 17:03:44 UTC  APPLY  places=10 changed=5 page_sha256=bb9e02796bf47bebf9dcd40ddfd0527192d2c55dea35d010fac46c02d2647ad9 answers_sha256=18c911ca1c6258a6cc0a9db57e03896ba3cfe84fdc7511ca075fb67858f403bf unknown_commands=0
2026-12-03 17:03:44 UTC  DONE  all conditions hold
```
