# How the run worked: Q156x4s_05_156-4_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_05_156-4_046

Page: cote 156-4, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 16:00:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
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
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:28 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=14
2026-12-02 15:52:57 UTC  CROP  P02 P02_c01.jpg scan_box=1447,77,1667,218 size=700x449
2026-12-02 15:52:57 UTC  CROP  P04 P04_c01.jpg scan_box=1149,197,1252,298 size=700x686
2026-12-02 15:52:57 UTC  CROP  P05 P05_c01.jpg scan_box=1263,429,1513,551 size=700x342
2026-12-02 15:52:58 UTC  CROP  P06 P06_c01.jpg scan_box=686,1563,1172,1684 size=700x174
2026-12-02 15:52:58 UTC  CROP  P08 P08_c01.jpg scan_box=287,1875,427,1976 size=700x505
2026-12-02 15:52:58 UTC  CROP  P09 P09_c01.jpg scan_box=1128,1867,1271,1938 size=700x348
2026-12-02 15:52:58 UTC  CROP  P10 P10_c01.jpg scan_box=298,1988,473,2076 size=700x352
2026-12-02 15:52:58 UTC  CROP  P11 P11_c01.jpg scan_box=673,1990,788,2096 size=700x645 on=G04
2026-12-02 15:52:58 UTC  CROP  P12 P12_c01.jpg scan_box=793,1947,952,2054 size=700x471 on=G04
2026-12-02 15:52:58 UTC  CROP  P12 P12_c02.jpg scan_box=1277,1946,1495,2035 size=700x286 on=G04
2026-12-02 15:52:59 UTC  CROP  P15 P15_c01.jpg scan_box=2,1581,316,1985 size=544x700 on=G03
2026-12-02 15:52:59 UTC  CROP  P18 P18_c01.jpg scan_box=16,1971,494,2345 size=700x548 on=G04
2026-12-02 15:52:59 UTC  CROP  X01 X01_c01.jpg scan_box=1285,1662,1667,1905 size=700x445 on=G03
2026-12-02 15:55:51 UTC  READINGS  places=11 letters=16 seen_sha256=a253720179a8f2471eae362abf527dd7b5bb0c8eac1b1e77e85c3c9c55365773
2026-12-02 16:00:15 UTC  APPLY  places=11 changed=8 page_sha256=a6e51ed9ffd218f3e47c20ee88d3fc11bce29ad6a073a6a9b0905fb1dd5e396a answers_sha256=4a7e54defe4b5ebd2b1b60a35ffaf3ba52ab3c2ac3a9eccfad1042fcf3b4e341 unknown_commands=0
2026-12-02 16:00:15 UTC  DONE  all conditions hold
```
