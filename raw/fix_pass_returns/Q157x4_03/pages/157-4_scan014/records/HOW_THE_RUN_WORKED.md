# How the run worked: Q157x4_03_157-4_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_03_157-4_014

Page: cote 157-4, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:28 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=25
2026-12-03 15:36:30 UTC  CROP  P01 P01_c01.jpg scan_box=519,117,641,193 size=700x436
2026-12-03 15:36:32 UTC  CROP  P02 P02_c01.jpg scan_box=504,442,626,518 size=700x436
2026-12-03 15:36:34 UTC  CROP  P03 P03_c01.jpg scan_box=763,506,884,591 size=700x492
2026-12-03 15:36:35 UTC  CROP  P04 P04_c01.jpg scan_box=891,462,1311,585 size=700x205
2026-12-03 15:36:36 UTC  CROP  P12 P12_c01.jpg scan_box=252,1576,578,1654 size=700x167
2026-12-03 15:36:37 UTC  CROP  P14 P14_c01.jpg scan_box=601,1695,1447,1814 size=700x98
2026-12-03 15:36:38 UTC  CROP  P14 P14_c02.jpg scan_box=257,1823,995,1950 size=700x120
2026-12-03 15:36:39 UTC  CROP  P17 P17_c01.jpg scan_box=1049,1876,1135,1958 size=700x667
2026-12-03 15:36:40 UTC  CROP  P18 P18_c01.jpg scan_box=1200,1874,1286,1950 size=700x619
2026-12-03 15:36:41 UTC  CROP  P19 P19_c01.jpg scan_box=282,2040,494,2113 size=700x241
2026-12-03 15:36:43 UTC  CROP  P20 P20_c01.jpg scan_box=869,2058,974,2136 size=700x520
2026-12-03 15:36:44 UTC  CROP  P22 P22_c01.jpg scan_box=486,2120,1257,2235 size=700x104
2026-12-03 15:36:45 UTC  CROP  P24 P24_c01.jpg scan_box=753,2242,964,2339 size=700x322
2026-12-03 15:38:08 UTC  READINGS  places=12 letters=12 seen_sha256=fe5429e6075f7b346c21e1755dc1787b1c52afa4e4c76744bc71b4bbb1e8fe4e
2026-12-03 15:40:04 UTC  CROP  P01 P01_c02.jpg scan_box=769,143,868,184 size=700x290
2026-12-03 15:40:05 UTC  CROP  X01 X01_c01.jpg scan_box=1182,2063,1660,2195 size=700x193 on=G04
2026-12-03 15:41:44 UTC  APPLY  places=12 changed=9 page_sha256=78767882269c4f3c11bc02e4b33232c60ad2bee375dd49a92a8e2e1f01786eca answers_sha256=51f0e07fb42d87f1b7c0cad7dff13ec0a27c78ace9098231e817f154544b206d unknown_commands=0
2026-12-03 15:41:44 UTC  DONE  all conditions hold
2026-12-03 16:05:48 UTC  DONE  all conditions hold
```
