# How the run worked: Q125_01_125_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q125_01_125_006

Page: cote 125, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:01 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=7
2026-12-02 11:56:33 UTC  CROP  P01 P01_c01.jpg scan_box=363,122,650,292 size=700x415
2026-12-02 11:56:33 UTC  CROP  P01 P01_c02.jpg scan_box=828,276,1566,376 size=700x95
2026-12-02 11:56:33 UTC  CROP  P02 P02_c01.jpg scan_box=811,533,1105,637 size=700x248
2026-12-02 11:56:34 UTC  CROP  P02 P02_c02.jpg scan_box=900,683,1710,806 size=700x106 on=page.jpg
2026-12-02 11:56:34 UTC  CROP  P03 P03_c01.jpg scan_box=421,923,810,1048 size=700x225
2026-12-02 11:56:34 UTC  CROP  P03 P03_c02.jpg scan_box=879,1232,1454,1336 size=700x127 on=G02
2026-12-02 11:56:34 UTC  CROP  P04 P04_c01.jpg scan_box=100,1448,418,1547 size=700x218
2026-12-02 11:56:34 UTC  CROP  P04 P04_c02.jpg scan_box=561,1711,897,1828 size=700x244
2026-12-02 11:56:35 UTC  CROP  P04 P04_c03.jpg scan_box=950,1459,1324,1698 size=700x447
2026-12-02 11:56:35 UTC  CROP  P05 P05_c01.jpg scan_box=749,1828,1136,1976 size=700x268 on=G03
2026-12-02 11:56:35 UTC  CROP  P06 P06_c01.jpg scan_box=415,2013,776,2112 size=700x192
2026-12-02 11:56:35 UTC  CROP  P07 P07_c01.jpg scan_box=235,2114,455,2207 size=700x296
2026-12-02 11:58:40 UTC  READINGS  places=7 letters=14 seen_sha256=4251e0333464c20d437138962e1fb61a798a671473ff25173ca11274484ea8a8
2026-12-02 12:01:57 UTC  APPLY  places=7 changed=4 page_sha256=0342648e5ad1bd39e0fe0cb8147ef701712a3f65ac075c9156d80544ac25e3d3 answers_sha256=6fc3f8acf72085b286d4f50a030d8a5adc0c9e8c21a9c437831c78898803fe13 unknown_commands=0
2026-12-02 12:01:57 UTC  DONE  all conditions hold
2026-12-02 12:17:40 UTC  DONE  all conditions hold
```
