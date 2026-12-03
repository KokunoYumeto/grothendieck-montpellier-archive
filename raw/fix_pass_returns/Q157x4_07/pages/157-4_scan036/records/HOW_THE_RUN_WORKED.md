# How the run worked: Q157x4_07_157-4_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_07_157-4_036

Page: cote 157-4, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:04 UTC.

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
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:43:49 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=14
2026-12-03 20:43:57 UTC  CROP  P03 P03_c01.jpg scan_box=455,340,918,496 size=700x236
2026-12-03 20:43:57 UTC  CROP  P04 P04_c01.jpg scan_box=1181,346,1672,463 size=700x167
2026-12-03 20:43:57 UTC  CROP  P05 P05_c01.jpg scan_box=341,808,537,919 size=700x396
2026-12-03 20:43:57 UTC  CROP  P08 P08_c01.jpg scan_box=725,1336,1015,1428 size=700x222
2026-12-03 20:43:57 UTC  CROP  P09 P09_c01.jpg scan_box=340,1429,905,1535 size=700x131
2026-12-03 20:43:57 UTC  CROP  P13 P13_c01.jpg scan_box=797,2013,1358,2124 size=700x139
2026-12-03 20:43:57 UTC  CROP  P13 P13_c02.jpg scan_box=1289,2005,1636,2104 size=700x200
2026-12-03 20:43:57 UTC  CROP  P14 P14_c01.jpg scan_box=522,2162,1297,2311 size=700x135
2026-12-03 20:44:08 UTC  READINGS  places=6 letters=6 seen_sha256=6b1a5d187de5a56ff9b31253ef29e9eae587131165f9d2b60e893d2ef23fb004
2026-12-03 20:44:42 UTC  APPLY  places=6 changed=4 page_sha256=95d6ad5fa3f945615c42b61e09a8bad6f156c57ee38633dfaf7c4061357f0f9f answers_sha256=e7a7c1fd423eb6bdcf5e1e4b446874dbf1fb7bbcc882d20a433bcac6bca71d4e unknown_commands=0
2026-12-03 20:44:42 UTC  DONE  all conditions hold
2026-12-03 20:45:04 UTC  DONE  all conditions hold
```
