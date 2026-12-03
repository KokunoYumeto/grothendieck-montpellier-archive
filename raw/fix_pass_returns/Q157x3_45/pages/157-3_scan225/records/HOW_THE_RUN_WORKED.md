# How the run worked: Q157x3_45_157-3_225

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_45_157-3_225

Page: cote 157-3, scan 225. Written by tools/done.py from out/progress.log, 2026-12-03 19:04:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:54:39 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=12
2026-12-03 18:55:41 UTC  CROP  P01 P01_c01.jpg scan_box=260,380,497,471 size=700x269
2026-12-03 18:55:41 UTC  CROP  P05 P05_c01.jpg scan_box=1456,1586,1658,1660 size=700x256 on=G03
2026-12-03 18:55:41 UTC  CROP  P09 P09_c01.jpg scan_box=489,2010,815,2121 size=700x238
2026-12-03 18:55:41 UTC  CROP  P09 P09_c02.jpg scan_box=1005,1955,1398,2064 size=700x194
2026-12-03 18:55:41 UTC  CROP  P11 P11_c01.jpg scan_box=1022,2147,1421,2230 size=700x146
2026-12-03 18:55:41 UTC  CROP  P12 P12_c01.jpg scan_box=926,2240,1209,2330 size=700x223
2026-12-03 18:55:41 UTC  CROP  P13 P13_c01.jpg scan_box=8,598,552,1278 size=560x700 on=page.jpg
2026-12-03 18:56:35 UTC  READINGS  places=6 letters=6 seen_sha256=adf99d8b71e6f5b13bb4899a7f3291e42508266aee0c579c50bff4ec0a03a7df
2026-12-03 18:57:48 UTC  CROP  P09 P09_c03.jpg scan_box=1442,1941,1549,2019 size=700x510
2026-12-03 18:58:54 UTC  APPLY  places=6 changed=6 page_sha256=2d290a7b1230437e4620d4955b83aec73e0fc40065f616b608f7f81b770a962d answers_sha256=2c88b00d97c228812ba3b7c12c50f90e425d51e683c9ccbe4e593748f776a293 unknown_commands=0
2026-12-03 18:58:54 UTC  DONE  all conditions hold
2026-12-03 19:04:53 UTC  DONE  all conditions hold
```
