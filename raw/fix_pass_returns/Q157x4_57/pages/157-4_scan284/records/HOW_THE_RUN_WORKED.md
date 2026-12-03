# How the run worked: Q157x4_57_157-4_284

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_57_157-4_284

Page: cote 157-4, scan 284. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:39 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=18
2026-12-03 15:48:24 UTC  CROP  P02 P02_c01.jpg scan_box=1244,94,1600,197 size=700x203
2026-12-03 15:48:24 UTC  CROP  P02 P02_c02.jpg scan_box=229,191,569,284 size=700x191
2026-12-03 15:48:24 UTC  CROP  P04 P04_c01.jpg scan_box=386,555,1080,677 size=700x123
2026-12-03 15:48:24 UTC  CROP  P04 P04_c02.jpg scan_box=1256,546,1648,665 size=700x212
2026-12-03 15:48:25 UTC  CROP  P05 P05_c01.jpg scan_box=574,789,965,977 size=700x337
2026-12-03 15:48:25 UTC  CROP  P06 P06_c01.jpg scan_box=277,977,753,1063 size=700x126
2026-12-03 15:48:25 UTC  CROP  P07 P07_c01.jpg scan_box=648,973,1160,1235 size=700x358
2026-12-03 15:48:25 UTC  CROP  P08 P08_c01.jpg scan_box=1194,921,1574,1043 size=700x225
2026-12-03 15:48:25 UTC  CROP  P11 P11_c01.jpg scan_box=744,1440,1032,1532 size=700x224
2026-12-03 15:48:26 UTC  CROP  P12 P12_c01.jpg scan_box=969,1549,1097,1633 size=700x459
2026-12-03 15:48:26 UTC  CROP  P14 P14_c01.jpg scan_box=1233,1848,1582,1963 size=700x231
2026-12-03 15:48:26 UTC  CROP  P18 P18_c01.jpg scan_box=1339,2221,1444,2302 size=700x540
2026-12-03 15:49:41 UTC  READINGS  places=10 letters=10 seen_sha256=fd6b219201fa1c1412656b8aa1d7f3c6c791d4c089ef49d3ebbc2a5d9dfdb653
2026-12-03 15:52:28 UTC  APPLY  places=10 changed=7 page_sha256=3461f489f195cc64e4ceb555432966f0587da01d7f634735ce96daf0708e7bac answers_sha256=def57053a0b6e3e00b9fdd2087d96fba08d4d7114d1e8ddb6f6542e68fe27f70 unknown_commands=0
2026-12-03 15:52:28 UTC  DONE  all conditions hold
```
