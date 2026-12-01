# How the run worked: N34_15_34_170

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_15_34_170

Page: cote 34, scan 170. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:48:19 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=8
2026-12-01 17:48:46 UTC  CROP  P07 P07_c01.jpg scan_box=749,938,798,997 size=581x700
2026-12-01 17:48:47 UTC  CROP  P18 P18_c01.jpg scan_box=1239,1286,1643,1364 size=700x135
2026-12-01 17:48:47 UTC  CROP  P21 P21_c01.jpg scan_box=823,1426,962,1488 size=700x312
2026-12-01 17:48:47 UTC  CROP  P24 P24_c01.jpg scan_box=711,1434,835,1510 size=700x429
2026-12-01 17:48:48 UTC  CROP  P31 P31_c01.jpg scan_box=37,1309,387,1652 size=700x686 on=page.jpg
2026-12-01 17:49:49 UTC  READINGS  places=5 letters=10 seen_sha256=0ef8a8eff0142e5df6ccbd796eb43d841aa359bd45afd0c9c032352e4dc0183a
2026-12-01 17:50:25 UTC  CROP  P18 P18_c02.jpg scan_box=1427,1288,1595,1355 size=700x279
2026-12-01 17:50:25 UTC  CROP  P16 P16_c01.jpg scan_box=456,1319,658,1396 size=700x267
2026-12-01 17:51:17 UTC  APPLY  places=5 changed=3 page_sha256=1eb825366d2629608b73796b11f0cb3d601a4c3a1c75249a7818550def43be69 answers_sha256=ebaf39df81e06e6e6728be1c6debbe9f5afac002b4faae6db4d75aa7b61f867d unknown_commands=0
2026-12-01 17:51:18 UTC  DONE  all conditions hold
2026-12-01 18:09:40 UTC  DONE  all conditions hold
```
