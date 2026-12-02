# How the run worked: Q10s_03_10_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_03_10_046

Page: cote 10, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:42 UTC  PLACES  places=6 pictures=7 his=1 placed_by_map=29
2026-12-02 15:54:22 UTC  CROP  P04 P04_c01.jpg scan_box=512,176,1033,280 size=700x140
2026-12-02 15:54:23 UTC  CROP  P15 P15_c01.jpg scan_box=951,984,1234,1088 size=700x257
2026-12-02 15:54:23 UTC  CROP  P17 P17_c01.jpg scan_box=1324,1142,1447,1215 size=700x415
2026-12-02 15:54:23 UTC  CROP  P18 P18_c01.jpg scan_box=318,1228,560,1293 size=700x188
2026-12-02 15:54:23 UTC  CROP  P18 P18_c02.jpg scan_box=898,1332,1026,1404 size=700x394
2026-12-02 15:54:23 UTC  CROP  P21 P21_c01.jpg scan_box=1029,1433,1137,1500 size=700x434
2026-12-02 15:54:23 UTC  CROP  P21 P21_c02.jpg scan_box=411,752,512,818 size=700x457 on=G03
2026-12-02 15:54:23 UTC  CROP  P26 P26_c01.jpg scan_box=852,1721,1079,1798 size=700x237
2026-12-02 15:54:24 UTC  CROP  X01 X01_c01.jpg scan_box=11,1011,249,1140 size=700x379 on=page.jpg
2026-12-02 15:55:30 UTC  READINGS  places=6 letters=8 seen_sha256=924de8e5e60f3b9b4a8ca6b6a62726f87e2d259ba2f3030abe3e0f9ecab77aed
2026-12-02 15:57:39 UTC  APPLY  places=6 changed=5 page_sha256=cfdfa6bc23520947da56bbeb18da8d4dfffd99cdf43412b5f74786b01b0c97f9 answers_sha256=75f15ecc2754d7a35787cb0f1a07d6adf9624a0ca9d3d6d76a22ef485b4e365d unknown_commands=0
2026-12-02 15:57:39 UTC  DONE  all conditions hold
```
