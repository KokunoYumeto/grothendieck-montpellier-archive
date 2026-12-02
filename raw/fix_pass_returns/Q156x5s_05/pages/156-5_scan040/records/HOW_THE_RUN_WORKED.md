# How the run worked: Q156x5s_05_156-5_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_05_156-5_040

Page: cote 156-5, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:57 UTC  PLACES  places=7 pictures=7 his=0 placed_by_map=15
2026-12-02 15:56:49 UTC  CROP  P05 P05_c01.jpg scan_box=321,610,761,721 size=700x177
2026-12-02 15:56:49 UTC  CROP  P08 P08_c01.jpg scan_box=1415,876,1651,936 size=700x178
2026-12-02 15:56:50 UTC  CROP  P10 P10_c01.jpg scan_box=227,973,840,1073 size=700x114
2026-12-02 15:56:50 UTC  CROP  P12 P12_c01.jpg scan_box=444,1135,648,1255 size=700x412
2026-12-02 15:56:50 UTC  CROP  P13 P13_c01.jpg scan_box=945,1377,1103,1509 size=700x585
2026-12-02 15:56:50 UTC  CROP  P13 P13_c02.jpg scan_box=1103,1344,1499,1552 size=700x368
2026-12-02 15:56:50 UTC  CROP  P15 P15_c01.jpg scan_box=877,1953,1174,2045 size=700x217
2026-12-02 15:56:50 UTC  CROP  P16 P16_c01.jpg scan_box=3,493,649,1123 size=700x683 on=page.jpg
2026-12-02 15:56:51 UTC  CROP  P16 P16_c02.jpg scan_box=0,932,653,1553 size=700x666 on=page.jpg
2026-12-02 15:56:51 UTC  CROP  P16 P16_c03.jpg scan_box=0,1250,601,1888 size=659x700 on=page.jpg
2026-12-02 15:58:48 UTC  READINGS  places=7 letters=8 seen_sha256=6272ffca0e013cba5032ef78d0c22f1a3e064966fb4837770085f5a677bf7b04
2026-12-02 16:00:34 UTC  CROP  X01 X01_c01.jpg scan_box=1295,1524,1508,1622 size=700x322 on=G04
2026-12-02 16:00:34 UTC  CROP  X02 X02_c01.jpg scan_box=848,1625,1016,1697 size=700x300 on=G05
2026-12-02 16:01:31 UTC  APPLY  places=7 changed=7 page_sha256=37f47307050cc42b535a971a5e209e162026c59399d497d7492c58c1585df169 answers_sha256=5e16f9ebe0360a09e69826de83811c133fa264f8c21e2c01af8bd5339a04a9d5 unknown_commands=0
2026-12-02 16:01:31 UTC  DONE  all conditions hold
```
