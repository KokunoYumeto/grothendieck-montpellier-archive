# How the run worked: Q44_02_44_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q44_02_44_008

Page: cote 44, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:24:01 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=17
2026-12-02 19:25:19 UTC  CROP  P01 P01_c01.jpg scan_box=255,459,330,512 size=700x495
2026-12-02 19:25:20 UTC  CROP  P02 P02_c01.jpg scan_box=704,459,800,528 size=700x503
2026-12-02 19:25:20 UTC  CROP  P03 P03_c01.jpg scan_box=1241,596,1348,654 size=700x379
2026-12-02 19:25:21 UTC  CROP  P04 P04_c01.jpg scan_box=1527,596,1592,653 size=700x614
2026-12-02 19:25:21 UTC  CROP  P17 P17_c01.jpg scan_box=399,2004,734,2077 size=700x153
2026-12-02 19:25:22 UTC  CROP  P18 P18_c01.jpg scan_box=1518,38,1618,157 size=588x700 on=page.jpg
2026-12-02 19:25:22 UTC  CROP  P19 P19_c01.jpg scan_box=15,1439,279,1665 size=700x599 on=page.jpg
2026-12-02 19:25:23 UTC  CROP  P20 P20_c01.jpg scan_box=15,1657,207,1837 size=700x656 on=page.jpg
2026-12-02 19:25:23 UTC  CROP  P21 P21_c01.jpg scan_box=19,1814,394,2124 size=700x579 on=page.jpg
2026-12-02 19:27:24 UTC  CROP  P19 P19_c02.jpg scan_box=31,1553,147,1666 size=700x682
2026-12-02 19:28:18 UTC  READINGS  places=9 letters=18 seen_sha256=617acbbbddebece5581a26c02dde5b786a969f6ef8d8135ed4cd356c1497dbc7
2026-12-02 19:30:05 UTC  CROP  P19 P19_c03.jpg scan_box=137,1546,180,1603 size=528x700
2026-12-02 19:38:24 UTC  APPLY  places=9 changed=3 page_sha256=8be55ee6ea50285b35f4320a0eaac84c3503ac1547d45d886c05639ea23e8f71 answers_sha256=66f1f95e98b3e3dbe845d01956ab3fbafef7a9489121d6165ccf69b1d63c9ac4 unknown_commands=0
2026-12-02 19:38:24 UTC  DONE  all conditions hold
2026-12-02 19:42:50 UTC  DONE  all conditions hold
```
