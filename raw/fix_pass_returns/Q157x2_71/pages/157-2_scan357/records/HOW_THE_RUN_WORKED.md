# How the run worked: Q157x2_71_157-2_357

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_71_157-2_357

Page: cote 157-2, scan 357. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:01 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=20
2026-12-03 15:56:22 UTC  CROP  P01 P01_c01.jpg scan_box=527,99,651,166 size=700x378
2026-12-03 15:56:23 UTC  CROP  P02 P02_c01.jpg scan_box=582,178,830,240 size=700x175
2026-12-03 15:56:24 UTC  CROP  P04 P04_c01.jpg scan_box=277,468,606,540 size=700x153
2026-12-03 15:56:25 UTC  CROP  P08 P08_c01.jpg scan_box=260,1227,461,1297 size=700x244
2026-12-03 15:56:25 UTC  CROP  P11 P11_c01.jpg scan_box=355,1542,551,1686 size=700x514
2026-12-03 15:56:26 UTC  CROP  P12 P12_c01.jpg scan_box=634,1528,934,1626 size=700x229
2026-12-03 15:56:26 UTC  CROP  P18 P18_c01.jpg scan_box=408,2221,693,2297 size=700x187
2026-12-03 15:56:27 UTC  CROP  P20 P20_c01.jpg scan_box=291,2268,744,2340 size=700x111
2026-12-03 15:56:27 UTC  CROP  X01 X01_c01.jpg scan_box=699,1981,963,2069 size=700x233 on=G05
2026-12-03 15:56:28 UTC  CROP  X02 X02_c01.jpg scan_box=1015,1638,1214,1714 size=700x267 on=G05
2026-12-03 15:57:29 UTC  CROP  X03 X03_c01.jpg scan_box=614,284,869,366 size=700x225 on=G01
2026-12-03 15:57:30 UTC  CROP  X04 X04_c01.jpg scan_box=934,520,1050,589 size=700x416 on=G02
2026-12-03 15:59:04 UTC  READINGS  places=8 letters=8 seen_sha256=e7582c57745d7680c1c796f5dfd9b9ecf1a01487c28ec1779a06269ef3e3154e
2026-12-03 16:02:41 UTC  APPLY  places=8 changed=10 page_sha256=b485c01398b2d60844b202ced345e52667b0fcc80475fa0292149adabad9d9b4 answers_sha256=b26f809e7008b2d8dd3dc6d3ed8b4df27a379f85947aa82827198122995ea3a9 unknown_commands=0
2026-12-03 16:02:41 UTC  DONE  all conditions hold
2026-12-03 16:03:15 UTC  DONE  all conditions hold
```
