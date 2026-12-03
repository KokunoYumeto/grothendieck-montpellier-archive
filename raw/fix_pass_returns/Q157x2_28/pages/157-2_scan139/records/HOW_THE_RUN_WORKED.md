# How the run worked: Q157x2_28_157-2_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_28_157-2_139

Page: cote 157-2, scan 139. Written by tools/done.py from out/progress.log, 2026-12-03 18:19:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:15:21 UTC  PLACES  places=6 pictures=7 his=0 placed_by_map=16
2026-12-03 18:16:03 UTC  CROP  P01 P01_c01.jpg scan_box=533,261,915,330 size=700x126
2026-12-03 18:16:03 UTC  CROP  P02 P02_c01.jpg scan_box=1137,385,1551,474 size=700x150
2026-12-03 18:16:04 UTC  CROP  P11 P11_c01.jpg scan_box=1352,1434,1618,1500 size=700x174
2026-12-03 18:16:04 UTC  CROP  P13 P13_c01.jpg scan_box=391,1979,747,2070 size=700x179
2026-12-03 18:16:04 UTC  CROP  P13 P13_c02.jpg scan_box=816,1941,1317,2052 size=700x155
2026-12-03 18:16:04 UTC  CROP  P15 P15_c01.jpg scan_box=392,2223,514,2284 size=700x350
2026-12-03 18:16:04 UTC  CROP  P16 P16_c01.jpg scan_box=533,2270,751,2330 size=700x193
2026-12-03 18:17:03 UTC  CROP  P13 P13_c03.jpg scan_box=391,1988,502,2068 size=700x505
2026-12-03 18:17:21 UTC  READINGS  places=6 letters=6 seen_sha256=5fc3966d7103ea4cc9573acd5e4fa5b5c483518e02a4727ac7aae853264a8b99
2026-12-03 18:19:37 UTC  APPLY  places=6 changed=3 page_sha256=5e9644c5c112ef129af73cf1347ed85b5d91e50f8fc84283c0ee8bb5e17270c0 answers_sha256=7b135ca8acb5fa842a2126d84b2a495b912d59f90678f8c9dd28513d2b093814 unknown_commands=0
2026-12-03 18:19:38 UTC  DONE  all conditions hold
```
