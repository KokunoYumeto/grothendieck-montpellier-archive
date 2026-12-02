# How the run worked: Q156x4s_05_156-4_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_05_156-4_044

Page: cote 156-4, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:37:55 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=39
2026-12-02 15:39:29 UTC  CROP  P01 P01_c01.jpg scan_box=587,122,728,200 size=700x387
2026-12-02 15:39:29 UTC  CROP  P02 P02_c01.jpg scan_box=795,119,1022,203 size=700x259
2026-12-02 15:39:29 UTC  CROP  P03 P03_c01.jpg scan_box=1050,131,1168,192 size=700x362
2026-12-02 15:39:30 UTC  CROP  P04 P04_c01.jpg scan_box=511,219,774,304 size=700x226
2026-12-02 15:39:30 UTC  CROP  P05 P05_c01.jpg scan_box=423,312,681,421 size=700x296
2026-12-02 15:39:30 UTC  CROP  P06 P06_c01.jpg scan_box=881,307,1110,389 size=700x251
2026-12-02 15:39:30 UTC  CROP  P07 P07_c01.jpg scan_box=258,425,572,519 size=700x210
2026-12-02 15:39:30 UTC  CROP  P08 P08_c01.jpg scan_box=618,540,910,756 size=700x518
2026-12-02 15:39:30 UTC  CROP  P10 P10_c01.jpg scan_box=753,830,899,924 size=700x451
2026-12-02 15:39:30 UTC  CROP  P11 P11_c01.jpg scan_box=946,828,1408,937 size=700x165
2026-12-02 15:39:31 UTC  CROP  P15 P15_c01.jpg scan_box=1276,997,1500,1078 size=700x253
2026-12-02 15:39:31 UTC  CROP  P19 P19_c01.jpg scan_box=1400,1288,1503,1371 size=700x564
2026-12-02 15:39:31 UTC  CROP  P22 P22_c01.jpg scan_box=960,1391,1591,1477 size=700x95
2026-12-02 15:39:31 UTC  CROP  P26 P26_c01.jpg scan_box=379,1910,749,2008 size=700x185
2026-12-02 15:39:31 UTC  CROP  P27 P27_c01.jpg scan_box=1227,1855,1598,1991 size=700x257
2026-12-02 15:39:31 UTC  CROP  P28 P28_c01.jpg scan_box=452,2008,813,2099 size=700x176
2026-12-02 15:39:31 UTC  CROP  P31 P31_c01.jpg scan_box=1049,2150,1186,2199 size=700x250
2026-12-02 15:39:32 UTC  CROP  P32 P32_c01.jpg scan_box=1377,2113,1573,2195 size=700x293
2026-12-02 15:39:32 UTC  CROP  P36 P36_c01.jpg scan_box=448,2259,592,2332 size=700x355
2026-12-02 15:39:32 UTC  CROP  P38 P38_c01.jpg scan_box=1186,2253,1535,2327 size=700x148
2026-12-02 15:39:32 UTC  CROP  P40 P40_c01.jpg scan_box=15,296,268,655 size=493x700 on=G01
2026-12-02 15:41:58 UTC  READINGS  places=21 letters=28 seen_sha256=d9a19eaca88041233f9c7ea0ba1a8c47d65d212b1280bacd08ca86337cc7651d
2026-12-02 15:43:47 UTC  CROP  X01 X01_c01.jpg scan_box=191,1300,353,1418 size=700x510 on=G04
2026-12-02 15:46:15 UTC  APPLY  places=21 changed=13 page_sha256=70ab152886222c237ef7c24dd73690854d3802ae92969e54d199df7c4ee9d7b8 answers_sha256=84f9d1c0b7db81f2b9ecea03455c00d7604d7396e05f1f82eebb76c9a5c0a4ea unknown_commands=0
2026-12-02 15:46:15 UTC  DONE  all conditions hold
```
