# How the run worked: Q154_06_154_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_06_154_071

Page: cote 154, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:26:41 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=13
2026-12-02 11:27:35 UTC  CROP  P01 P01_c01.jpg scan_box=303,539,870,661 size=700x151
2026-12-02 11:27:35 UTC  CROP  P03 P03_c01.jpg scan_box=1277,1125,1366,1218 size=670x700
2026-12-02 11:27:36 UTC  CROP  P03 P03_c02.jpg scan_box=1379,1120,1539,1221 size=700x442
2026-12-02 11:27:36 UTC  CROP  P05 P05_c01.jpg scan_box=932,1382,1233,1489 size=700x249
2026-12-02 11:27:37 UTC  CROP  P02 P02_c01.jpg scan_box=980,1125,1236,1219 size=700x257
2026-12-02 11:27:37 UTC  CROP  P08 P08_c01.jpg scan_box=502,1768,872,1865 size=700x184
2026-12-02 11:27:38 UTC  CROP  P10 P10_c01.jpg scan_box=1270,1759,1488,1846 size=700x279
2026-12-02 11:27:38 UTC  CROP  P11 P11_c01.jpg scan_box=399,1892,510,1968 size=700x479
2026-12-02 11:28:33 UTC  CROP  P03 P03_c03.jpg scan_box=1485,1129,1551,1224 size=486x700
2026-12-02 11:29:03 UTC  READINGS  places=8 letters=14 seen_sha256=969575544c0901f78849e3ad2580887a8dc3b7bff12c96c389c192a5bc05c001
2026-12-02 11:30:29 UTC  CROP  X01 X01_c01.jpg scan_box=174,1687,834,1792 size=700x111 on=G03
2026-12-02 11:31:32 UTC  APPLY-STOPPED  row P11: confidence is ''; write high, medium or low.
2026-12-02 11:31:38 UTC  APPLY  places=8 changed=4 page_sha256=8b9a650fc4cd19d7b50eec6b02150782ea1c2a12f5f15eb39b9ba0a9ef440fae answers_sha256=0c8034d90e2ae967e33dc2c5d40d423bd34dd36e64cb4d9e5360be8004a91872 unknown_commands=0
2026-12-02 11:31:39 UTC  DONE  all conditions hold
2026-12-02 12:11:14 UTC  DONE  all conditions hold
```
