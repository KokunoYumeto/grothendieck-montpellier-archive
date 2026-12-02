# How the run worked: Q10s_07_10_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_07_10_098

Page: cote 10, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:23 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=15
2026-12-02 15:58:58 UTC  CROP  P01 P01_c01.jpg scan_box=590,141,741,242 size=700x468
2026-12-02 15:58:58 UTC  CROP  P01 P01_c02.jpg scan_box=776,132,1000,293 size=700x503
2026-12-02 15:58:59 UTC  CROP  P04 P04_c01.jpg scan_box=1254,515,1330,590 size=700x691
2026-12-02 15:58:59 UTC  CROP  P07 P07_c01.jpg scan_box=252,749,536,808 size=700x145
2026-12-02 15:58:59 UTC  CROP  P08 P08_c01.jpg scan_box=827,738,1129,818 size=700x185
2026-12-02 15:58:59 UTC  CROP  P09 P09_c01.jpg scan_box=1225,742,1354,813 size=700x385
2026-12-02 15:58:59 UTC  CROP  P11 P11_c01.jpg scan_box=919,925,1116,999 size=700x263
2026-12-02 15:58:59 UTC  CROP  P12 P12_c01.jpg scan_box=389,1049,486,1108 size=700x426
2026-12-02 15:59:00 UTC  CROP  P13 P13_c01.jpg scan_box=547,1109,741,1215 size=700x382
2026-12-02 15:59:00 UTC  CROP  P15 P15_c01.jpg scan_box=516,1484,977,1744 size=700x395
2026-12-02 15:59:00 UTC  CROP  P17 P17_c01.jpg scan_box=32,2208,156,2336 size=678x700 on=page.jpg
2026-12-02 15:59:42 UTC  CROP  X01 X01_c01.jpg scan_box=1234,919,1363,992 size=700x396 on=G03
2026-12-02 15:59:42 UTC  CROP  P15 P15_c02.jpg scan_box=578,1986,990,2124 size=700x234
2026-12-02 16:00:30 UTC  READINGS  places=10 letters=14 seen_sha256=8b6684540b0f84d4b5045e14e9b0a042d73998e8026e16962c57aff75c0f265f
2026-12-02 16:03:37 UTC  APPLY  places=10 changed=4 page_sha256=7c7a7897534fae6c350195d2a106f858afda579cdf752a2ce842dc995228f9d3 answers_sha256=493df6dea960a67c34bdad8d37eb2c32723be3c477d182b08b44296a2c3282c1 unknown_commands=0
2026-12-02 16:03:37 UTC  DONE  all conditions hold
```
