# How the run worked: Q132_05_132_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_05_132_026

Page: cote 132, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 08:41:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:28:58 UTC  PLACES  places=2 pictures=5 his=0 placed_by_map=32
2026-12-03 08:29:58 UTC  CROP  P16 P16_c01.jpg scan_box=950,1204,1050,1244 size=700x280
2026-12-03 08:29:58 UTC  CROP  P25 P25_c01.jpg scan_box=634,1643,897,1691 size=700x128
2026-12-03 08:30:33 UTC  READINGS  places=2 letters=2 seen_sha256=021372483196b47d858a8f6934bf7b4ff55b92d80d880ddf61471a608ffa93f7
2026-12-03 08:31:31 UTC  CROP  P02 P02_c01.jpg scan_box=321,886,432,930 size=700x277 on=G01
2026-12-03 08:31:31 UTC  CROP  P10 P10_c01.jpg scan_box=970,973,1305,1016 size=700x90 on=G01
2026-12-03 08:33:03 UTC  APPLY  places=2 changed=2 page_sha256=4385e51c16c401b007976a5b1f2ea5dd4e3227f984f4c68d0e06142e7d038efe answers_sha256=3a7f29edeb283ba2874111226ddd55465a370c61013f407331557ee02771a4df unknown_commands=0
2026-12-03 08:33:03 UTC  DONE  all conditions hold
2026-12-03 08:41:18 UTC  DONE  all conditions hold
```
