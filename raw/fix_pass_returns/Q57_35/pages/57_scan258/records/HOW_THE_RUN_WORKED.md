# How the run worked: Q57_35_57_258

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_35_57_258

Page: cote 57, scan 258. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:27:07 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=9
2026-12-03 14:27:51 UTC  CROP  P01 P01_c01.jpg scan_box=912,157,1201,264 size=700x259
2026-12-03 14:27:51 UTC  CROP  P03 P03_c01.jpg scan_box=376,284,771,357 size=700x129
2026-12-03 14:27:51 UTC  CROP  P03 P03_c02.jpg scan_box=824,304,1382,353 size=700x61
2026-12-03 14:27:51 UTC  CROP  P05 P05_c01.jpg scan_box=1005,337,1384,395 size=700x107
2026-12-03 14:27:51 UTC  CROP  P06 P06_c01.jpg scan_box=1186,425,1470,489 size=700x158
2026-12-03 14:27:51 UTC  CROP  P08 P08_c01.jpg scan_box=1002,515,1161,604 size=700x392
2026-12-03 14:27:52 UTC  CROP  P09 P09_c01.jpg scan_box=288,1035,945,1427 size=700x418
2026-12-03 14:27:52 UTC  CROP  P10 P10_c01.jpg scan_box=26,15,267,461 size=378x700
2026-12-03 14:27:52 UTC  CROP  P10 P10_c02.jpg scan_box=26,384,267,895 size=330x700
2026-12-03 14:27:52 UTC  CROP  P11 P11_c01.jpg scan_box=24,868,467,948 size=700x126 on=G03
2026-12-03 14:28:28 UTC  CROP  P05 P05_c02.jpg scan_box=742,319,1129,387 size=700x123
2026-12-03 14:28:28 UTC  CROP  P02 P02_c01.jpg scan_box=1001,270,1161,345 size=700x328
2026-12-03 14:29:37 UTC  READINGS  places=9 letters=17 seen_sha256=b132b934ed10478d0b3dece1d717fb3569fece5bc85565ce6eebe1bab7b597fc
2026-12-03 14:32:20 UTC  APPLY  places=9 changed=4 page_sha256=2081b4ce1a8891e74c730a4e11571942d17fe0252a184323906e9263a5e2376a answers_sha256=afd4e525fec74e84c3e69cfb6b34d08bb24ae5444357e9a35950112c1568f651 unknown_commands=0
2026-12-03 14:32:20 UTC  DONE  all conditions hold
2026-12-03 14:45:52 UTC  DONE  all conditions hold
```
