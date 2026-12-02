# How the run worked: Q12s_10_12_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_10_12_148

Page: cote 12, scan 148. Written by tools/done.py from out/progress.log, 2026-12-02 16:30:07 UTC.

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
| a letter | 1 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:24:23 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=14
2026-12-02 16:24:35 UTC  CROP  P02 P02_c01.jpg scan_box=237,827,920,908 size=700x83
2026-12-02 16:24:35 UTC  CROP  P03 P03_c01.jpg scan_box=523,878,599,955 size=691x700
2026-12-02 16:24:35 UTC  CROP  P04 P04_c01.jpg scan_box=900,954,1153,1021 size=700x185
2026-12-02 16:24:36 UTC  CROP  P05 P05_c01.jpg scan_box=247,1062,773,1130 size=700x90
2026-12-02 16:24:36 UTC  CROP  P07 P07_c01.jpg scan_box=788,1478,987,1558 size=700x281
2026-12-02 16:24:36 UTC  CROP  P08 P08_c01.jpg scan_box=794,1579,915,1648 size=700x399
2026-12-02 16:24:36 UTC  CROP  P08 P08_c02.jpg scan_box=946,1531,1315,1638 size=700x203
2026-12-02 16:24:36 UTC  CROP  P13 P13_c01.jpg scan_box=412,1954,505,2034 size=700x602
2026-12-02 16:24:36 UTC  CROP  P14 P14_c01.jpg scan_box=613,2013,794,2104 size=700x352
2026-12-02 16:24:37 UTC  CROP  P15 P15_c01.jpg scan_box=14,1974,224,2152 size=700x593
2026-12-02 16:24:37 UTC  CROP  P15 P15_c02.jpg scan_box=22,1774,334,2020 size=700x552
2026-12-02 16:25:09 UTC  READINGS  places=9 letters=10 seen_sha256=c7a69e1fd9a88f813e2bf192f0ae2fa834e0080f6ca5e1ce1e1f5c5893194670
2026-12-02 16:26:00 UTC  APPLY  places=9 changed=4 page_sha256=ce19f346d3c1f875c937c4b1f7a220870b4abd881cc7f7d504e74e81e83453bc answers_sha256=60c03cc9989aae3dba5fcf3089386347ddac33537bc3c1064eea6f77dce92287 unknown_commands=0
2026-12-02 16:26:00 UTC  DONE  all conditions hold
2026-12-02 16:30:07 UTC  DONE  all conditions hold
```
