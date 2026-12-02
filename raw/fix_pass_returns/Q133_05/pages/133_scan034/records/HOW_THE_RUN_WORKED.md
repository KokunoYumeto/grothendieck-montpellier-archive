# How the run worked: Q133_05_133_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_05_133_034

Page: cote 133, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 19:46:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| PLAIN | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:43:20 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=9
2026-12-02 19:43:55 UTC  CROP  P01 P01_c01.jpg scan_box=1942,68,2015,124 size=700x537
2026-12-02 19:43:55 UTC  CROP  P02 P02_c01.jpg scan_box=2075,158,2197,220 size=700x356
2026-12-02 19:43:56 UTC  CROP  P04 P04_c01.jpg scan_box=2006,173,2080,250 size=673x700
2026-12-02 19:43:57 UTC  CROP  P05 P05_c01.jpg scan_box=2206,202,2309,282 size=700x544
2026-12-02 19:43:58 UTC  CROP  P06 P06_c01.jpg scan_box=1742,400,1940,497 size=700x343
2026-12-02 19:43:58 UTC  CROP  P09 P09_c01.jpg scan_box=1147,1581,1279,1681 size=700x530 on=page.jpg
2026-12-02 19:44:45 UTC  READINGS  places=6 letters=12 seen_sha256=8bf1fd6a3b65c8d8747ba67816327d97267488843a23c827eea7d32572a4d2dc
2026-12-02 19:45:47 UTC  CROP  P02 P02_c02.jpg scan_box=2196,169,2310,223 size=700x332
2026-12-02 19:45:47 UTC  CROP  P05 P05_c02.jpg scan_box=1295,433,1464,487 size=700x224
2026-12-02 19:46:34 UTC  APPLY  places=6 changed=4 page_sha256=22353060b1475e668098d49baa05208b107961b47ad901aa601fb3af454900d3 answers_sha256=f1f1623d186bf55a764e5a24a7785476ef07b8189eade289a12dfc408554ac02 unknown_commands=0
2026-12-02 19:46:35 UTC  DONE  all conditions hold
```
