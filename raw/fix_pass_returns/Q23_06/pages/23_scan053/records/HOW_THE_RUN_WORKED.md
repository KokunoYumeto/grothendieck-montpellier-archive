# How the run worked: Q23_06_23_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_06_23_053

Page: cote 23, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:15 UTC.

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

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:33:27 UTC  PLACES  places=2 pictures=5 his=0 placed_by_map=9
2026-12-02 19:34:04 UTC  CROP  P03 P03_c01.jpg scan_box=1254,830,1662,902 size=700x124
2026-12-02 19:34:05 UTC  CROP  P08 P08_c01.jpg scan_box=1122,1542,1258,1603 size=700x314
2026-12-02 19:34:33 UTC  READINGS  places=2 letters=3 seen_sha256=3ed6df3b0a2c8d2057023352f567afb6c10c87ba85f0d653e028b2aefaa0de18
2026-12-02 19:35:45 UTC  CROP  X01 X01_c01.jpg scan_box=221,1258,381,1319 size=700x267 on=G04
2026-12-02 19:35:45 UTC  CROP  P01 P01_c01.jpg scan_box=1487,205,1600,260 size=700x341 on=G01
2026-12-02 19:36:16 UTC  APPLY  places=2 changed=2 page_sha256=7448aa7417f7aab628c6227c1a4ee8e9b4b5f48e1440e7dfd93fed7c15b77814 answers_sha256=5264235d6c96d977e34d9d86ed1d1596432bea8e03647c90379d69bd9c2632d2 unknown_commands=0
2026-12-02 19:36:16 UTC  DONE  all conditions hold
2026-12-02 19:42:15 UTC  DONE  all conditions hold
```
