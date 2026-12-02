# How the run worked: Q11_30_11_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_30_11_013

Page: cote 11, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:45 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=11
2026-12-02 08:40:13 UTC  CROP  P02 P02_c01.jpg scan_box=473,161,820,242 size=700x163
2026-12-02 08:40:13 UTC  CROP  P02 P02_c02.jpg scan_box=977,163,1259,348 size=700x459
2026-12-02 08:40:13 UTC  CROP  P03 P03_c01.jpg scan_box=120,222,336,466 size=620x700
2026-12-02 08:40:14 UTC  CROP  P04 P04_c01.jpg scan_box=73,864,436,990 size=700x243
2026-12-02 08:40:14 UTC  CROP  P05 P05_c01.jpg scan_box=853,684,1078,779 size=700x296
2026-12-02 08:40:14 UTC  CROP  P05 P05_c02.jpg scan_box=1024,775,1410,1042 size=700x484
2026-12-02 08:40:14 UTC  CROP  P06 P06_c01.jpg scan_box=818,882,903,914 size=700x264
2026-12-02 08:40:14 UTC  CROP  P07 P07_c01.jpg scan_box=818,914,903,950 size=700x296
2026-12-02 08:40:14 UTC  CROP  P08 P08_c01.jpg scan_box=868,1081,1180,1166 size=700x191
2026-12-02 08:40:15 UTC  CROP  P10 P10_c01.jpg scan_box=17,1473,312,1634 size=700x382
2026-12-02 08:40:15 UTC  CROP  P11 P11_c01.jpg scan_box=789,1437,1146,1611 size=700x341
2026-12-02 08:40:15 UTC  CROP  P11 P11_c02.jpg scan_box=1241,1429,1564,1682 size=700x548
2026-12-02 08:40:15 UTC  CROP  P11 P11_c03.jpg scan_box=1201,1683,1382,1758 size=700x290
2026-12-02 08:42:08 UTC  READINGS  places=9 letters=18 seen_sha256=164ab5966dd0b38861306694425de1a710c7399066cf1482bfd67c180956eae9
2026-12-02 08:43:28 UTC  APPLY  places=9 changed=3 page_sha256=93d6ad77b29bdfdf2b865510a85601bf4d911aaea58f505455155e6649105487 answers_sha256=de2ae07ec6204c35663827868bf4bab315960523d521ef524684c4d155107f8d unknown_commands=0
2026-12-02 08:43:28 UTC  DONE  all conditions hold
2026-12-02 09:28:00 UTC  DONE  all conditions hold
```
