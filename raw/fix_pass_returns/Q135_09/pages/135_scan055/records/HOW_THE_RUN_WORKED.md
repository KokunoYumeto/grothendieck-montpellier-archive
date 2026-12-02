# How the run worked: Q135_09_135_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_09_135_055

Page: cote 135, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:04:01 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=19
2026-12-02 13:05:00 UTC  CROP  P01 P01_c01.jpg scan_box=1345,176,1640,250 size=700x176
2026-12-02 13:05:00 UTC  CROP  P01 P01_c02.jpg scan_box=180,168,613,260 size=700x149
2026-12-02 13:05:01 UTC  CROP  P01 P01_c03.jpg scan_box=180,892,613,1003 size=700x179
2026-12-02 13:05:01 UTC  CROP  P02 P02_c01.jpg scan_box=296,1033,374,1099 size=700x592
2026-12-02 13:05:01 UTC  CROP  P03 P03_c01.jpg scan_box=490,1226,699,1298 size=700x241
2026-12-02 13:05:02 UTC  CROP  P03 P03_c02.jpg scan_box=1043,1221,1421,1298 size=700x143
2026-12-02 13:05:02 UTC  CROP  P04 P04_c01.jpg scan_box=300,1341,372,1401 size=700x583
2026-12-02 13:05:03 UTC  CROP  P05 P05_c01.jpg scan_box=299,1416,354,1479 size=611x700
2026-12-02 13:05:03 UTC  CROP  P06 P06_c01.jpg scan_box=180,1505,475,1590 size=700x202
2026-12-02 13:05:04 UTC  CROP  P06 P06_c02.jpg scan_box=813,1502,1395,1597 size=700x114
2026-12-02 13:05:04 UTC  CROP  P06 P06_c03.jpg scan_box=1404,1504,1672,1598 size=700x246
2026-12-02 13:05:04 UTC  CROP  P08 P08_c01.jpg scan_box=569,1590,760,1659 size=700x253
2026-12-02 13:05:05 UTC  CROP  P16 P16_c01.jpg scan_box=425,1871,513,1954 size=700x660
2026-12-02 13:05:05 UTC  CROP  P17 P17_c01.jpg scan_box=282,1964,336,2018 size=700x700
2026-12-02 13:05:52 UTC  READINGS  places=9 letters=18 seen_sha256=867294f98012e7093dc7987ceeb9272e02d930b4b875c739acc799bdc5624522
2026-12-02 13:08:05 UTC  APPLY  places=9 changed=2 page_sha256=2da07dcc09c4a166234e21bdd55ef8210af34afc153a6b38fe4a80c71b1be305 answers_sha256=416670d1ca012c0c3586451ce6f7b88288df3ab0ed2caa9892b0fa36bba482df unknown_commands=0
2026-12-02 13:08:06 UTC  DONE  all conditions hold
2026-12-02 13:23:02 UTC  DONE  all conditions hold
```
