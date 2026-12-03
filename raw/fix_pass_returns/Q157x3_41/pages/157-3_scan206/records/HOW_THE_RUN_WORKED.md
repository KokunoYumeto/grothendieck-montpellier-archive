# How the run worked: Q157x3_41_157-3_206

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_41_157-3_206

Page: cote 157-3, scan 206. Written by tools/done.py from out/progress.log, 2026-12-03 19:00:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:55:11 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=22
2026-12-03 18:55:54 UTC  CROP  P02 P02_c01.jpg scan_box=490,218,760,323 size=700x272
2026-12-03 18:55:54 UTC  CROP  P02 P02_c02.jpg scan_box=765,220,1056,383 size=700x392
2026-12-03 18:55:54 UTC  CROP  P03 P03_c01.jpg scan_box=610,421,704,493 size=700x536
2026-12-03 18:55:54 UTC  CROP  P04 P04_c01.jpg scan_box=769,484,1067,622 size=700x324
2026-12-03 18:55:54 UTC  CROP  P07 P07_c01.jpg scan_box=238,1514,573,1639 size=700x261
2026-12-03 18:55:54 UTC  CROP  P12 P12_c01.jpg scan_box=1146,1585,1267,1648 size=700x364
2026-12-03 18:55:55 UTC  CROP  P16 P16_c01.jpg scan_box=1195,1829,1438,1942 size=700x326
2026-12-03 18:55:55 UTC  CROP  P18 P18_c01.jpg scan_box=1143,1943,1500,2035 size=700x180
2026-12-03 18:55:55 UTC  CROP  P19 P19_c01.jpg scan_box=590,2108,720,2173 size=700x350
2026-12-03 18:56:56 UTC  READINGS  places=8 letters=8 seen_sha256=5eda48460a20a07c40af99a5da742a2c9ab2c912d4fcc28a9e33b5796825ce1b
2026-12-03 18:58:34 UTC  CROP  P17 P17_c01.jpg scan_box=643,1994,1047,2071 size=700x133
2026-12-03 18:58:34 UTC  CROP  P05 P05_c01.jpg scan_box=1311,932,1674,1072 size=700x270 on=page.jpg
2026-12-03 19:00:10 UTC  APPLY  places=8 changed=5 page_sha256=9f5c36c30a285935409fe41e18b24fb30e5f87c59f7ce627acc9579a31c862f4 answers_sha256=438af0aae78e583ffb3626c734acc32df2856887a0eb269242e161d2ae5fb4c1 unknown_commands=0
2026-12-03 19:00:10 UTC  DONE  all conditions hold
2026-12-03 19:00:40 UTC  DONE  all conditions hold
```
