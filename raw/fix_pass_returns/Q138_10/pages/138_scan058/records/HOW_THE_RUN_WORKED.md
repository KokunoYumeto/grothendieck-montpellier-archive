# How the run worked: Q138_10_138_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_10_138_058

Page: cote 138, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:44 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=20
2026-12-02 12:42:59 UTC  CROP  P01 P01_c01.jpg scan_box=546,227,952,332 size=700x181
2026-12-02 12:42:59 UTC  CROP  P06 P06_c01.jpg scan_box=442,975,649,1056 size=700x274
2026-12-02 12:42:59 UTC  CROP  P07 P07_c01.jpg scan_box=1015,981,1262,1062 size=700x230
2026-12-02 12:42:59 UTC  CROP  P10 P10_c01.jpg scan_box=1010,1444,1375,1532 size=700x169
2026-12-02 12:43:00 UTC  CROP  P11 P11_c01.jpg scan_box=381,1545,469,1608 size=700x501
2026-12-02 12:43:00 UTC  CROP  P14 P14_c01.jpg scan_box=808,1725,1474,1798 size=700x77
2026-12-02 12:43:00 UTC  CROP  P15 P15_c01.jpg scan_box=932,1773,1060,1832 size=700x323
2026-12-02 12:43:00 UTC  CROP  P17 P17_c01.jpg scan_box=572,1985,669,2051 size=700x476
2026-12-02 12:43:00 UTC  CROP  P20 P20_c01.jpg scan_box=867,2179,1150,2344 size=700x408
2026-12-02 12:43:01 UTC  CROP  P20 P20_c02.jpg scan_box=1133,2186,1428,2287 size=700x240
2026-12-02 12:43:01 UTC  CROP  P20 P20_c03.jpg scan_box=1062,2276,1490,2349 size=700x119
2026-12-02 12:44:03 UTC  READINGS  places=9 letters=18 seen_sha256=281123a6188768923198aab09d95ca21be97a1a0396be3998acd8d68f85129c2
2026-12-02 12:46:45 UTC  APPLY  places=9 changed=7 page_sha256=1822d622512bd9c74f53ece278c9d4a9c424a964f737f7e4739eda74b1d86104 answers_sha256=c5be291ea2f0301d4b8e01fdf9c4f1504a17cfbfe1e690f09216815bcb2cbeca unknown_commands=0
2026-12-02 12:46:45 UTC  DONE  all conditions hold
2026-12-02 13:23:42 UTC  APPLY  places=9 changed=7 page_sha256=1822d622512bd9c74f53ece278c9d4a9c424a964f737f7e4739eda74b1d86104 answers_sha256=9600ea3d5e1bfc80874afa9b98c897ffc0e0a9ac159b227f423f8e66c5031784 unknown_commands=0
2026-12-02 13:23:42 UTC  DONE  all conditions hold
2026-12-02 13:26:28 UTC  DONE  all conditions hold
```
