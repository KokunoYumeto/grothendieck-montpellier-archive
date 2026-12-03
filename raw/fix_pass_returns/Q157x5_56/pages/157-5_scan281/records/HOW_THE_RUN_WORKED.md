# How the run worked: Q157x5_56_157-5_281

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_56_157-5_281

Page: cote 157-5, scan 281. Written by tools/done.py from out/progress.log, 2026-12-03 15:36:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:44 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=23
2026-12-03 15:32:58 UTC  CROP  P01 P01_c01.jpg scan_box=716,101,935,191 size=700x288
2026-12-03 15:32:58 UTC  CROP  P02 P02_c01.jpg scan_box=393,193,578,299 size=700x401
2026-12-03 15:32:59 UTC  CROP  P08 P08_c01.jpg scan_box=178,553,581,704 size=700x262
2026-12-03 15:32:59 UTC  CROP  P08 P08_c02.jpg scan_box=566,543,948,665 size=700x224
2026-12-03 15:32:59 UTC  CROP  P12 P12_c01.jpg scan_box=1016,829,1644,1046 size=700x242
2026-12-03 15:32:59 UTC  CROP  P12 P12_c02.jpg scan_box=261,1156,625,1264 size=700x208
2026-12-03 15:33:00 UTC  CROP  P14 P14_c01.jpg scan_box=276,1509,483,1613 size=700x352
2026-12-03 15:33:00 UTC  CROP  P15 P15_c01.jpg scan_box=763,1570,840,1651 size=665x700
2026-12-03 15:33:01 UTC  CROP  P17 P17_c01.jpg scan_box=949,1865,1308,1973 size=700x211
2026-12-03 15:33:01 UTC  CROP  P18 P18_c01.jpg scan_box=935,1978,1027,2053 size=700x571
2026-12-03 15:33:01 UTC  CROP  P19 P19_c01.jpg scan_box=1034,1966,1225,2041 size=700x275
2026-12-03 15:33:01 UTC  CROP  P20 P20_c01.jpg scan_box=635,2152,825,2251 size=700x365
2026-12-03 15:33:02 UTC  CROP  P20 P20_c02.jpg scan_box=843,2108,1203,2242 size=700x261
2026-12-03 15:33:02 UTC  CROP  P23 P23_c01.jpg scan_box=1549,2218,1636,2294 size=700x611
2026-12-03 15:34:31 UTC  READINGS  places=11 letters=11 seen_sha256=876e99124d2592f21d3e5a2ac10ffd63b29a86f47cdcd83d330183c08c84a927
2026-12-03 15:36:39 UTC  APPLY  places=11 changed=9 page_sha256=e392d49e9794634f7ad394914600f29e05e734bb050438391872b8ef585e6638 answers_sha256=ee6163bde880fda3be5457ed21571af2f558d0db372617a173c0bf936d39ffc1 unknown_commands=0
2026-12-03 15:36:39 UTC  DONE  all conditions hold
```
